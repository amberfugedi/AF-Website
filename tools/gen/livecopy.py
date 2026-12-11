"""The flagship's real copy, lifted from the live page at build time.

THIS MODULE EXISTS BECAUSE OF A MISTAKE. Every concept built on
2026-12-10 and 11 was written from a condensed version of the content
in concepts.py, which was made when the brief was "composition only,
do not rewrite the copy". That condensation quietly dropped the best
writing on the page:

    "Growth puts weight on the parts of a function nobody looks at."
    "A function rebuilt while things are going well is a planning
     exercise. The same work started once growth has already outpaced
     the structure is a rescue, and it costs a year."
    "A model written alone is a document."
    "People develop inside roles that have somewhere to go, rather than
     leaving to find the next step."
    "Most of my attention goes to the conditions around the work rather
     than the work itself."

...along with the whole "Leading the function. Staying close to the
work." section. Twelve rounds of layout work went onto a page that had
already lost its voice, which is why each round improved the layout and
the page kept getting worse.

So no concept writes its own copy any more. It reads the live page,
exactly as shell.py reads the nav and footer, and if a block is missing
from a design it is missing visibly rather than silently.

Run from tools/gen/.
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
SRC = os.path.join(ROOT, 'work-marketing-function-next-stage.html')


def _clean(html):
    """Collapse whitespace but keep inline markup (em, strong, a)."""
    return re.sub(r'\s+', ' ', html).strip()


def _text(html):
    return _clean(re.sub(r'<[^>]+>', '', html))


def _paras(block):
    return [_clean(m.group(1)) for m in re.finditer(r'<p[^>]*>(.*?)</p>', block, re.S)]


def load():
    src = open(SRC).read()
    main = src[src.index('<main'):src.index('</main>')]
    d = {}

    d['h1'] = _text(re.search(r'<h1[^>]*>(.*?)</h1>', main, re.S).group(1))
    d['cat'] = _text(re.search(r'class="cst-cat"[^>]*>(.*?)</p>', main, re.S).group(1))
    d['deck'] = _clean(re.search(r'class="cst-deck"[^>]*>(.*?)</p>', main, re.S).group(1))

    aside = re.search(r'class="cst-aside"(.*?)</aside>', main, re.S)
    d['meta'] = [(_text(k), _text(v)) for k, v in
                 re.findall(r'<dt[^>]*>(.*?)</dt>\s*<dd[^>]*>(.*?)</dd>', aside.group(1), re.S)]

    # chapters: each <section class="cst-chapter"> with its heading and paragraphs
    d['chapters'] = []
    for ch in re.finditer(r'<section class="cst-chapter"[^>]*id="([^"]*)"(.*?)</section>', main, re.S):
        cid, inner = ch.group(1), ch.group(2)
        h = re.search(r'<h2[^>]*>(.*?)</h2>', inner, re.S)
        d['chapters'].append(dict(id=cid, heading=_clean(h.group(1)) if h else '',
                                  paras=_paras(inner), html=inner))

    # the five workstreams
    d['workstreams'] = []
    ol = re.search(r'<ol class="cst-ws"(.*?)</ol>', main, re.S)
    if ol:
        for i, li in enumerate(re.findall(r'<li[^>]*>(.*?)</li>', ol.group(1), re.S), 1):
            h = re.search(r'<h3[^>]*>(.*?)</h3>', li, re.S)
            d['workstreams'].append(dict(n='%02d' % i, h=_text(h.group(1)) if h else '',
                                         paras=_paras(li)))

    # the approved figures, with their period labels
    d['results'] = [(_text(n), _clean(w), _text(t)) for n, w, t in re.findall(
        r'class="cst-res-n"[^>]*>(.*?)</[^>]+>\s*<[^>]*class="cst-res-w"[^>]*>(.*?)</[^>]+>\s*'
        r'<[^>]*class="cst-res-when"[^>]*>(.*?)</', main, re.S)]
    note = re.search(r'class="cst-res-note"[^>]*>(.*?)</p>', main, re.S)
    d['results_note'] = _clean(note.group(1)) if note else ''

    # before / after
    was = [_text(x) for x in re.findall(r'class="cst-was"[^>]*>(.*?)</', main, re.S)]
    now = [_text(x) for x in re.findall(r'class="cst-now"[^>]*>(.*?)</', main, re.S)]
    hblock = re.search(r'class="cst-ba-head"[^>]*>(.*?)</div>', main, re.S)
    heads = [_text(x) for x in re.findall(r'<span[^>]*>(.*?)</span>', hblock.group(1), re.S)] \
        if hblock else []
    d['ba'] = list(zip(was, now))
    d['ba_heads'] = heads or ['The starting point', 'The direction']

    # the two-column leadership split
    duo = re.search(r'class="cst-duo"(.*?)</div>\s*</div>', main, re.S)
    d['duo'] = []
    if duo:
        for col in re.finditer(r'<div[^>]*>\s*<h3[^>]*>(.*?)</h3>(.*?)(?=<div[^>]*>\s*<h3|\Z)',
                               duo.group(1), re.S):
            items = [_text(li) for li in re.findall(r'<li[^>]*>(.*?)</li>', col.group(2), re.S)]
            sub = re.search(r'<p[^>]*>(.*?)</p>', col.group(2), re.S)
            d['duo'].append(dict(h=_text(col.group(1)),
                                 sub=_clean(sub.group(1)) if sub else '', items=items))

    # the reflection -- the site's quiet quote banner, not a blockquote
    br = re.search(r'<section class="bridge"(.*?)</section>', main, re.S)
    d['quote'] = [_clean(x) for x in
                  re.findall(r'class="bridge-line[^"]*"[^>]*>(.*?)</p>', br.group(1), re.S)] \
        if br else []

    return d


if __name__ == '__main__':
    d = load()
    words = 0
    for k, v in d.items():
        if isinstance(v, list):
            print('%-14s %d' % (k, len(v)))
        elif isinstance(v, str):
            print('%-14s %s' % (k, v[:70]))
    for ch in d['chapters']:
        words += sum(len(_text(p).split()) for p in ch['paras'])
        print('  chapter %-10s %-52s %d paras' % (ch['id'], _text(ch['heading'])[:50],
                                                  len(ch['paras'])))
    for w in d['workstreams']:
        print('  ws %s %-50s %d paras' % (w['n'], w['h'][:50], len(w['paras'])))
    for c in d['duo']:
        print('  duo %-28s %d items' % (c['h'][:28], len(c['items'])))
    print('quote paras:', len(d['quote']))
