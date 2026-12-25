"""Flag prose patterns covered by the book's style guide (STYLE-GUIDE.md).

The checker reads the text of the PreTeXt source (mathematics, code, TikZ, and
comments are skipped) and reports candidate phrases in these groups:

  dash        em dash, en dash, or double hyphen in prose
  contrast    "not X but Y", "X, not Y", "not just/only/merely", "rather than"
  defensive   hedges, apologies, reassurance, self-justification
  negative    a negation that often has a clean affirmative form
  filler      words that add emphasis without information
  template    checkpoint wording "in your own words"

Mathematical negation (nonexistence, counterexamples, false converses, domain
restrictions) is legitimate, so "negative" and "contrast" hits are candidates
to read, while "dash", "defensive", and "template" hits should reach zero.

Usage: python tools/style_lint.py [--summary] [path fragments ...]
"""
import collections
import glob
import re
import sys

from lxml import etree

SKIP = {"m", "me", "men", "md", "mdn", "c", "pre", "latex-image", "asymptote",
        "program", "macros", "latex-image-preamble", "url", "cd"}
BLOCK = {"p", "title", "caption", "description", "shorttitle", "li", "cell"}

RULES = {
    "dash": [r"[\u2013\u2014]", r"(?<=\w)\s?--\s?(?=\w)", r"\w - \w"],
    "contrast": [
        r"\bnot (?:just|only|merely|simply)\b",
        r"\bnot\b[^.;:?!]{1,60}\bbut\b",
        r", not (?:a|an|the|by|to|from|in|on|with|because|at|as|its|merely|every|all)\b",
        r"\brather than\b", r"\binstead of\b",
        r"\b(?:is|are|was|were|does|do) not\b[^.?!]{1,80}[.]\s+(?:It|They|This|That) (?:is|are|was|were)\b",
    ],
    "defensive": [
        r"\bof course\b", r"\badmittedly\b", r"\bto be fair\b", r"\bdon't worry\b",
        r"\bdo not worry\b", r"\bno need to\b", r"\bunfortunately\b", r"\bhonest(?:ly)?\b",
        r"\bstrictly speaking\b", r"\bto be (?:clear|sure|precise|honest)\b",
        r"\bdo not (?:be|panic|memorize)\b", r"\bwe do not claim\b", r"\bmake no claim\b",
        r"\bbeware\b", r"\bdanger(?:ous)?\b", r"\bmust be careful\b", r"\bbe careful\b",
        r"\b(?:at first|on first) (?:sight|glance)\b", r"\bmay (?:seem|look|feel|sound)\b",
        r"\bmight (?:seem|look|feel|sound)\b", r"\bnot (?:perfect|magic|mysterious|a trick|an accident|optional|decoration|decorative)\b",
        r"\bpretend(?:s|ing)?\b", r"\bexcuse\b", r"\bapolog", r"\bsilly\b", r"\bfail to\b",
    ],
    "negative": [
        r"\b(?:is|are|was|were|does|do|did|has|have|can|could|should|would|will|need|must|may) not\b",
        r"\bcannot\b", r"\bn't\b", r"\bnever\b", r"\bnothing\b", r"\bno longer\b", r"\bnor\b",
        r"\bnot\b",
    ],
    "filler": [
        r"\bjust\b", r"\bsimply\b", r"\bvery\b", r"\breally\b", r"\bactually\b", r"\bclearly\b",
        r"\bobviously\b", r"\bbasically\b", r"\bmerely\b", r"\bquite\b", r"\bindeed\b",
        r"\bit is important to\b", r"\bnote that\b", r"\bin fact\b",
    ],
    "template": [r"\bin your own words\b"],
}
COMPILED = {k: [re.compile(p, re.I) for p in v] for k, v in RULES.items()}


def text_of(element):
    parts = [element.text or ""]
    for child in element:
        if isinstance(child.tag, str):
            name = etree.QName(child).localname
            if name in SKIP:
                parts.append(" \u25a1 ")
            elif name in BLOCK or name in {"ol", "ul", "dl", "tabular"}:
                parts.append(" \u00b6 ")
            else:
                parts.append(text_of(child))
        parts.append(child.tail or "")
    return "".join(parts)


def blocks(root):
    for element in root.iter():
        if isinstance(element.tag, str) and etree.QName(element).localname in BLOCK:
            text = re.sub(r"\s+", " ", text_of(element)).strip()
            if text:
                yield element.sourceline, text


def main():
    args = [a for a in sys.argv[1:] if a != "--summary"]
    summary = "--summary" in sys.argv
    files = sorted(glob.glob("source/**/*.ptx", recursive=True)
                   + glob.glob("source/**/*.xml", recursive=True))
    if args:
        files = [f for f in files if any(a in f.replace("\\", "/") for a in args)]
    totals = collections.Counter()
    table = collections.defaultdict(collections.Counter)
    for path in files:
        root = etree.parse(path).getroot()
        match = re.search(r"(ch\d\d|app[A-F])", path)
        unit = match.group(1) if match else "other"
        for line, text in blocks(root):
            table[unit]["words"] += len(text.split())
            for group, patterns in COMPILED.items():
                spans = set()
                for pattern in patterns:
                    for hit in pattern.finditer(text):
                        if any(a < hit.end() and hit.start() < b for a, b in spans):
                            continue
                        spans.add(hit.span())
                        totals[group] += 1
                        table[unit][group] += 1
                        if not summary:
                            left = max(0, hit.start() - 70)
                            print(f"{path}:{line}: [{group}] ...{text[left:hit.end() + 70]}...")
    groups = ["words"] + list(RULES)
    print("unit\t" + "\t".join(groups))
    for unit in sorted(table):
        print(unit + "\t" + "\t".join(str(table[unit][g]) for g in groups))
    print("total\t" + "\t".join(str(sum(table[u][g] for u in table)) for g in groups))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    main()
