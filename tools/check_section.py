"""Check PreTeXt section files quickly, without building the book.

For each file (or each file matching a path fragment) this reports:

  * XML syntax errors and control characters left by careless escaping
  * PreTeXt schema messages (installed schema, salve engine, needs node)
  * duplicate xml:id values and dangling xref targets, over the whole book
  * xref elements that need text="title" because their target has no number
  * exercise parts with fewer than two hints, and written answers in the public source
  * examples and asides without a descriptive title
  * unbalanced braces, environments, or \\left/\\right in mathematics
  * dash, defensive, and template hits from tools/style_lint.py

Usage: python tools/check_section.py PATH_FRAGMENT [PATH_FRAGMENT ...]
       python tools/check_section.py --all
"""
import collections
import concurrent.futures
import glob
import os
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from lxml import etree

sys.path.insert(0, os.path.dirname(__file__))
import style_lint  # noqa: E402

XML_ID = "{http://www.w3.org/XML/1998/namespace}id"
SALVE = Path.home() / ".ptx" / "2.53.0"


def source_files():
    return sorted(p.replace("\\", "/") for p in
                  glob.glob("source/**/*.ptx", recursive=True)
                  + glob.glob("source/**/*.xml", recursive=True))


def schema_messages(path):
    """Validate one division by wrapping it in a minimal book."""
    shim = SALVE / "salve" / "ptx-jing-shim.mjs"
    schema = SALVE / "core" / "schema" / "pretext-dev.rng"
    if not shim.exists():
        return ["schema check skipped: salve validator is not installed"]
    text = Path(path).read_text(encoding="utf-8")
    text = re.sub(r"^\ufeff?\s*<\?xml[^>]*\?>", "", text)
    head = ('<pretext xmlns:xi="http://www.w3.org/2001/XInclude" xml:lang="en-US"><docinfo/>'
            '<book xml:id="wrap-book"><title>w</title><chapter xml:id="wrap-chapter"><title>w</title>')
    wrapped = head + text + "</chapter></book></pretext>"
    with tempfile.TemporaryDirectory() as folder:
        target = Path(folder) / "wrapped.xml"
        target.write_text(wrapped, encoding="utf-8", newline="\n")
        run = subprocess.run(["node", str(shim), str(schema), str(target)],
                             capture_output=True, text=True, encoding="utf-8")
    out = []
    for line in (run.stdout + run.stderr).splitlines():
        match = re.match(r"^.*wrapped\.xml:(\d+):\d+: (.*)$", line)
        if match:
            out.append(f"line {match.group(1)}: schema: {match.group(2)}")
        elif line.strip():
            out.append("schema: " + line.strip())
    return out


def math_messages(root):
    out = []
    for node in root.iter("m", "me", "men", "mrow", "md", "mdn"):
        if node.tag in {"md", "mdn"} and node.find("mrow") is not None:
            continue
        tex = "".join(node.itertext())
        bare = re.sub(r"\\[\\{}]", "", tex)
        depth = 0
        for char in bare:
            depth += (char == "{") - (char == "}")
            if depth < 0:
                break
        if depth:
            out.append(f"line {node.sourceline}: unbalanced braces: {tex.strip()[:80]}")
        if len(re.findall(r"\\left(?![a-zA-Z])", tex)) != len(re.findall(r"\\right(?![a-zA-Z])", tex)):
            out.append(f"line {node.sourceline}: \\left/\\right mismatch: {tex.strip()[:80]}")
        begins = collections.Counter(re.findall(r"\\begin\{(\w+\*?)\}", tex))
        ends = collections.Counter(re.findall(r"\\end\{(\w+\*?)\}", tex))
        if begins != ends:
            out.append(f"line {node.sourceline}: begin/end mismatch: {tex.strip()[:80]}")
        if re.search(r"(?<!\\)&", tex):
            out.append(f"line {node.sourceline}: raw ampersand in math (use \\amp): {tex.strip()[:80]}")
        if "$" in tex:
            out.append(f"line {node.sourceline}: dollar sign inside math")
    return out


def exercise_messages(root):
    out = []
    for item in root.iter("exercise"):
        name = item.get(XML_ID) or "(no xml:id)"
        if item.get(XML_ID) is None:
            out.append(f"line {item.sourceline}: exercise without xml:id")
        if item.find("title") is None:
            out.append(f"{name}: no title")
        parts = item.findall("task") or [item]
        for number, part in enumerate(parts, 1):
            where = f"{name}, part {number}" if len(parts) > 1 else name
            if len(part.findall("hint")) < 2:
                out.append(f"{where}: fewer than two hints")
        if item.find(".//answer") is not None or item.find(".//solution") is not None:
            out.append(f"{name}: written answer in the public source (see STYLE-GUIDE.md)")
        choices = item.find("choices")
        if choices is not None and not choices.xpath("choice[@correct='yes']"):
            out.append(f"{name}: multiple choice without a correct choice")
    for item in list(root.iter("example")) + list(root.iter("aside")):
        title = item.find("title")
        words = "".join(title.itertext()).strip() if title is not None else ""
        if not words or re.fullmatch(r"(Example|Examples|Aside)\.?", words):
            out.append(f"line {item.sourceline}: {item.tag} needs a descriptive title")
    return out


def lint_messages(root):
    out = []
    for line, text in style_lint.blocks(root):
        for group in ("dash", "defensive", "template"):
            for pattern in style_lint.COMPILED[group]:
                for hit in pattern.finditer(text):
                    left = max(0, hit.start() - 40)
                    out.append(f"line {line}: style/{group}: ...{text[left:hit.end() + 40]}...")
    return out


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    files = source_files()
    if "--all" in sys.argv:
        chosen = files
    else:
        chosen = [f for f in files if any(a.replace("\\", "/") in f for a in sys.argv[1:])]
    if not chosen:
        print(__doc__)
        return 2
    owners, refs, bad = collections.defaultdict(list), [], {}
    unnumbered, plain = set(), []
    for path in files:
        try:
            root = etree.parse(path).getroot()
        except etree.XMLSyntaxError as error:
            bad[path] = str(error)
            continue
        for node in root.iter():
            if not isinstance(node.tag, str):
                continue
            if node.get(XML_ID):
                owners[node.get(XML_ID)].append(path)
                if node.tag in {"subsection", "subsubsection", "paragraphs"}:
                    unnumbered.add(node.get(XML_ID))
            if node.tag == "xref" and node.get("ref"):
                found = [(path, node.sourceline, r) for r in re.split(r"[\s,]+", node.get("ref")) if r]
                refs += found
                if node.get("text") not in {"title", "custom"}:
                    plain += found
    sections = [p for p in chosen if p not in bad and etree.parse(p).getroot().tag == "section"]
    with concurrent.futures.ThreadPoolExecutor(min(8, os.cpu_count() or 1)) as pool:
        schema = dict(zip(sections, pool.map(schema_messages, sections)))
    total = 0
    for path in chosen:
        messages = []
        raw = Path(path).read_bytes()
        control = re.search(rb"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]", raw)
        if control:
            messages.append(f"control character at byte {control.start()} (broken escape such as \\f or \\b)")
        if path in bad:
            messages.append("XML syntax: " + bad[path])
        else:
            root = etree.parse(path).getroot()
            messages += schema.get(path, [])
            messages += math_messages(root) + exercise_messages(root) + lint_messages(root)
            for node in root.iter():
                if isinstance(node.tag, str) and len(owners.get(node.get(XML_ID), [])) > 1:
                    messages.append(f"duplicate xml:id {node.get(XML_ID)}")
            messages += [f"line {line}: dangling xref {ref}" for p, line, ref in refs
                         if p == path and ref not in owners]
            messages += [f"line {line}: xref {ref} needs text=\"title\" (target has no number)"
                         for p, line, ref in plain if p == path and ref in unnumbered]
        total += len(messages)
        print(("OK    " if not messages else "CHECK ") + path)
        for message in messages:
            print("      " + message)
    others = [p for p in bad if p not in chosen]
    if others:
        print("other files with XML errors right now:", ", ".join(others))
    print(f"{len(chosen)} file(s), {total} message(s)")
    return 1 if total else 0


if __name__ == "__main__":
    sys.exit(main())
