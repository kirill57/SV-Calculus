"""Open every collapsed block on the built pages and check what is inside.

Usage: python tools/audit_collapsed.py [page-name fragment ...] [--out report.json] [--jobs 6]
Checks each page of output/web: MathJax errors, missing images, duplicate ids,
unresolved cross-references, and content wider than the page at 1300 px and 390 px.
Run after `python tools/ptx.py build web --no-generate`.
"""
from concurrent.futures import ProcessPoolExecutor
from functools import partial
from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
from pathlib import Path
from threading import Thread
import json
import sys
import time

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]
WEB = ROOT / 'output/web'


class Quiet(SimpleHTTPRequestHandler):
    def log_message(self, *args):
        pass


OPEN = '''() => {
  const all=[...document.querySelectorAll('details')];
  all.forEach(d=>d.open=true);
  const n=s=>document.querySelectorAll('details'+s).length;
  return {details:all.length, asides:n('.aside-like'), examples:n('.example-like'),
          hints:n('.hint'), answers:n('.answer'), solutions:n('.solution')};
}'''
TYPESET = '''() => !window.MathJax?.typesetPromise ? false : Promise.race([
  MathJax.startup.promise.then(()=>MathJax.typesetPromise()).then(()=>true),
  new Promise(r=>setTimeout(()=>r(false),60000))])'''
CHECK = '''() => {
  const ids={}; document.querySelectorAll('[id]').forEach(e=>{ids[e.id]=(ids[e.id]||0)+1});
  const main=document.querySelector('main')||document.body;
  const raw=[]; const w=document.createTreeWalker(main,NodeFilter.SHOW_TEXT);
  while(w.nextNode()){const t=w.currentNode, p=t.parentElement;
    if(p.closest('script,style,pre,code,mjx-container,.process-math,annotation')) continue;
    if(/\\\\\\(|\\\\\\)|\\\\(frac|dfrac|int|sum|text)\\b|\\[\\[|\\?\\?/.test(t.data)) raw.push(t.data.trim().slice(0,90));}
  return {
    mathErrors:[...document.querySelectorAll('mjx-merror,[data-mjx-error]')].map(e=>e.getAttribute('data-mjx-error')||e.textContent),
    brokenImages:[...main.querySelectorAll('img')].filter(e=>!(e.complete&&e.naturalWidth>0)).map(e=>e.getAttribute('src')),
    duplicateIds:Object.keys(ids).filter(k=>ids[k]>1&&!k.startsWith('MJX')&&!k.startsWith('MathJax')),
    rawTex:raw, math:document.querySelectorAll('mjx-container').length};
}'''
WIDE = '''() => {
  const out=[]; const limit=document.documentElement.clientWidth;
  document.querySelectorAll('main .ptx-content *, main table, main img, main mjx-container').forEach(e=>{
    if(e.closest('mjx-container')&&e.tagName!=='MJX-CONTAINER') return;
    if(e.closest('mjx-assistive-mml')) return;
    const r=e.getBoundingClientRect(); if(!r.width) return;
    if(r.right>limit+3){
      let q=e.parentElement, ok=false;
      while(q&&q!==document.body){const s=getComputedStyle(q); if(/auto|scroll|hidden/.test(s.overflowX)){ok=true;break;} q=q.parentElement;}
      if(!ok){const h=e.closest('[id]'); out.push((h?h.id:'?')+' '+e.tagName+' +'+Math.round(r.right-limit));}
    }});
  return {page:document.documentElement.scrollWidth>innerWidth+5, items:[...new Set(out)].slice(0,8)};
}'''


def sweep(pages):
    """Check a list of pages in one browser; return the results and the findings."""
    server = ThreadingHTTPServer(('127.0.0.1', 0), partial(Quiet, directory=str(WEB)))
    Thread(target=server.serve_forever, daemon=True).start()
    results, lines = [], []
    with sync_playwright() as pw:
        browser = pw.chromium.launch(channel='msedge')
        page = browser.new_page(viewport={'width': 1300, 'height': 900})
        errors = []
        page.on('pageerror', lambda e: errors.append(str(e)[:200]))
        page.on('response', lambda r: errors.append(f'{r.status} {r.url}')
                if r.status >= 400 and '127.0.0.1' in r.url else None)
        for name in pages:
            errors.clear()
            start = time.time()
            page.set_viewport_size({'width': 1300, 'height': 900})
            page.goto(f'http://127.0.0.1:{server.server_port}/{name}', wait_until='load', timeout=60000)
            try:
                page.wait_for_function('!!(window.MathJax && MathJax.startup && MathJax.startup.promise)', timeout=20000)
                counts = page.evaluate(OPEN)
                done = page.evaluate(TYPESET)
            except Exception as exc:  # a page without mathematics has no MathJax promise
                counts, done = {'details': 0}, f'no MathJax: {str(exc)[:60]}'
            page.wait_for_timeout(300)
            r = page.evaluate(CHECK)
            r['wideDesktop'] = page.evaluate(WIDE)
            page.set_viewport_size({'width': 390, 'height': 844})
            page.wait_for_timeout(300)
            r['widePhone'] = page.evaluate(WIDE)
            r.update(page=name, typeset=done, errors=list(errors), seconds=round(time.time() - start, 1), **counts)
            results.append(r)
            problems = {k: r[k] for k in ('mathErrors', 'brokenImages', 'duplicateIds', 'rawTex', 'errors') if r[k]}
            for k in ('wideDesktop', 'widePhone'):
                if r[k]['page'] or r[k]['items']:
                    problems[k] = r[k]
            if done is not True:
                problems['typeset'] = done
            if problems:
                lines.append(name + ' ' + json.dumps(problems, ensure_ascii=False)[:900])
        browser.close()
    server.shutdown()
    return results, lines


def main():
    args = sys.argv[1:]
    out, jobs = None, 6
    if '--out' in args:
        i = args.index('--out')
        out = Path(args[i + 1])
        del args[i:i + 2]
    if '--jobs' in args:
        i = args.index('--jobs')
        jobs = int(args[i + 1])
        del args[i:i + 2]
    pages = sorted(p.name for p in WEB.glob('*.html'))
    pages = [p for p in pages if not args or any(a in p for a in args)]
    # Deal the pages out by size so that every browser gets a similar share.
    pages.sort(key=lambda name: -(WEB / name).stat().st_size)
    jobs = max(1, min(jobs, len(pages)))
    with ProcessPoolExecutor(jobs) as pool:
        done = list(pool.map(sweep, [pages[i::jobs] for i in range(jobs)]))
    results = sorted((r for part, _ in done for r in part), key=lambda r: r['page'])
    lines = sorted(line for _, part in done for line in part)
    bad = len(lines)
    if lines:
        print('\n'.join(lines))
    total = {k: sum(r.get(k, 0) for r in results) for k in ('details', 'asides', 'examples', 'hints', 'answers', 'solutions', 'math')}
    print(f'{len(results)} pages, {bad} with findings; {total}')
    if out:
        out.write_text(json.dumps(results, indent=1, ensure_ascii=False), encoding='utf-8')


if __name__ == '__main__':
    main()
