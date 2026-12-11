"""Read any case study page into a common shape.

livecopy.py only understands the flagship. Designing a template for the
set needs a reader that works on all eight, because the set is not
uniform: 244 words to 1,439, three pages with a figures band, one with
a before/after, one with a progression.

Every field is optional. A layout that uses one has to cope with it
being empty, which is the whole point -- a template that only looks
right on the richest page is not a template.

Run from tools/gen/.
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

SLUGS = ['marketing-function-next-stage', 'demand-generation-to-revenue',
         'membersfirst-credit-union', 'scan-optics', 'stormwaterone',
         'business-intelligence', 'robert-james-restoration', 'a2-exteriors']


def _c(h):
    return re.sub(r'\s+', ' ', h).strip()


def _t(h):
    return _c(re.sub(r'<[^>]+>', '', h))


def load(slug):
    src = open(os.path.join(ROOT, 'work-%s.html' % slug)).read()
    main = src[src.index('<main'):src.index('</main>')]
    d = dict(slug=slug)

    d['h1'] = _t(re.search(r'<h1[^>]*>(.*?)</h1>', main, re.S).group(1))
    cat = re.search(r'class="cst-(?:cat|eyebrow)[^"]*"[^>]*>(.*?)</p>', main, re.S)
    d['cat'] = _t(cat.group(1)) if cat else ''
    deck = re.search(r'class="cst-(?:deck|intro)[^"]*"[^>]*>(.*?)</p>', main, re.S)
    d['deck'] = _c(deck.group(1)) if deck else ''

    aside = re.search(r'class="cst-meta[^"]*"(.*?)</dl>', main, re.S)
    d['meta'] = [(_t(k), _t(v)) for k, v in re.findall(
        r'<dt[^>]*>(.*?)</dt>\s*<dd[^>]*>(.*?)</dd>', aside.group(1), re.S)] if aside else []

    # narrative sections: a heading and the paragraphs under it, from
    # either the chapter template (flagship) or the section one (rest)
    d['sections'] = []
    for sec in re.finditer(r'<section class="cst-(?:chapter|sec)[^"]*"[^>]*>(.*?)</section>', main, re.S):
        inner = sec.group(1)
        h = re.search(r'<h2[^>]*>(.*?)</h2>', inner, re.S)
        paras = [_c(p) for p in re.findall(r'<p[^>]*>(.*?)</p>', inner, re.S)
                 if 'cst-res-note' not in p and 'cst-disclosure' not in p]
        calls = [(_t(a), _c(b)) for a, b in re.findall(
            r'<li[^>]*>\s*<h3[^>]*>(.*?)</h3>\s*<p[^>]*>(.*?)</p>', inner, re.S)]
        if h or paras:
            d['sections'].append(dict(h=_c(h.group(1)) if h else '', paras=paras, calls=calls))

    # figures: the band on most pages, the results strip on the flagship
    figs = re.findall(
        r'class="cm-fig"[^>]*>(.*?)</span>\s*<span class="cm-(?:what|lab)"[^>]*>(.*?)</span>'
        r'(?:\s*<span class="cm-when"[^>]*>(.*?)</span>)?', main, re.S)
    if not figs:
        figs = re.findall(r'class="cst-res-n"[^>]*>(.*?)</span><span class="cst-res-w"[^>]*>(.*?)'
                          r'</span><span\s*class="cst-res-when"[^>]*>(.*?)</span>', main, re.S)
    d['figures'] = [(_t(a), _c(b), _t(c or '')) for a, b, c in figs]
    note = re.search(r'class="(?:cm-note|cst-res-note)"[^>]*>(.*?)</p>', main, re.S)
    d['fig_note'] = _c(note.group(1)) if note else ''

    was = [_t(x) for x in re.findall(r'class="cst-was"[^>]*>(.*?)</span></span>', main, re.S)]
    now = [_t(x) for x in re.findall(r'class="cst-now"[^>]*>(.*?)</span></span>', main, re.S)]
    d['ba'] = list(zip(was, now))
    hb = re.search(r'class="cst-ba-head"[^>]*>(.*?)</div>', main, re.S)
    d['ba_heads'] = [_t(x) for x in re.findall(r'<span[^>]*>(.*?)</span>', hb.group(1), re.S)] \
        if hb else []

    br = re.search(r'<section class="bridge"(.*?)</section>', main, re.S)
    d['quote'] = [_c(x) for x in re.findall(r'class="bridge-line[^"]*"[^>]*>(.*?)</p>',
                                            br.group(1), re.S)] if br else []

    duo = re.search(r'class="cst-duo"(.*?)</div>\s*</div>', main, re.S)
    d['duo'] = []
    if duo:
        for col in re.finditer(r'<h3[^>]*>(.*?)</h3>(.*?)(?=<h3|\Z)', duo.group(1), re.S):
            items = [_t(li) for li in re.findall(r'<li[^>]*>(.*?)</li>', col.group(2), re.S)]
            d['duo'].append(dict(h=_t(col.group(1)), items=items))

    flat = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', main))
    d['words'] = len(flat.split())
    return d


if __name__ == '__main__':
    print('%-32s %6s %5s %5s %5s %5s %5s %5s' %
          ('slug', 'words', 'secs', 'figs', 'ba', 'duo', 'quote', 'meta'))
    for s in SLUGS:
        d = load(s)
        print('%-32s %6d %5d %5d %5d %5d %5d %5d' % (
            s[:32], d['words'], len(d['sections']), len(d['figures']), len(d['ba']),
            len(d['duo']), len(d['quote']), len(d['meta'])))
