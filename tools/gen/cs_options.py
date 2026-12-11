"""Three case study templates, each rendered at both extremes of the set.

Amber, 2026-12-11: "create a few options for case study pages in
general. The goal is to tell a story and make it engaging looking."

The brief is the set, not the flagship, and the set is lopsided:

    marketing-function-next-stage   1439 words   4 figures
    a2-exteriors                     244 words   0 figures

Everything built earlier tonight was designed for the rich page and
would look starved on the thin one. So each option here is designed
against a2-exteriors first and then checked on the flagship, and each
is rendered at BOTH so the difference is visible rather than claimed.

What all eight pages actually share: an h1, a deck, three to five rows
of engagement meta, and one to six narrative sections. Half have a
figures band. Only the flagship has a before/after, a leadership duo or
a closing quote. So the three options are three different answers to
the same question -- what carries a page when the prose is thin:

  A  The record   the engagement meta becomes the evidence, not a sidebar
  B  The arc      three labelled beats, so the story shows even when short
  C  The feature  typographic: a large opening, a pull-quote from the copy

No option invents content. C's pull-quote is lifted from a <strong>
phrase already in the page, so it is Amber's emphasis, not mine.

Run from tools/gen/.
"""
import os
import re
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shell
import concepts
import anycopy

OUT = concepts.OUT
LONG, SHORT = 'marketing-function-next-stage', 'a2-exteriors'

CSS = '''
.cs { max-width: 1180px; margin: 0 auto; padding: 0 clamp(20px, 4vw, 48px); }
.cs-narrow { max-width: 760px; }
.cs-eyebrow { font-family: var(--font-body); font-size: var(--fs-eyebrow); font-weight: 600;
  letter-spacing: 0.12em; text-transform: uppercase; color: var(--muted); margin: 0; }
.cs-eyebrow-coral { color: var(--coral-deep); }
.cs-h1 { font-family: var(--font-display); font-weight: 400; font-size: var(--fs-h1);
  line-height: 1.1; letter-spacing: -0.015em; color: var(--ink); margin: 14px 0 0;
  text-wrap: balance; }
.cs-deck { font-size: var(--fs-intro); line-height: 1.55; color: var(--body); margin: 20px 0 0; }
.cs-h2 { font-family: var(--font-display); font-weight: 400; font-size: var(--fs-h2);
  line-height: 1.2; color: var(--ink); margin: 0; text-wrap: balance; }
.cs-h3 { font-family: var(--font-display); font-weight: 500; font-size: var(--fs-h4);
  line-height: 1.26; color: var(--ink); margin: 0; }
.cs-p { font-size: var(--fs-body); line-height: 1.68; color: var(--body); margin: 0; }
.cs-p + .cs-p { margin-top: 16px; }
.cs-p strong { color: var(--ink); font-weight: 600; }
.cs-sec { padding: clamp(40px, 4.8vw, 76px) 0 0; }
.cs-calls { list-style: none; margin: 18px 0 0; padding: 0; }
.cs-calls li { border-top: 1px solid var(--line); padding: 16px 0; }
.cs-calls p { margin: 8px 0 0; font-size: var(--fs-body); line-height: 1.6; color: var(--body); }

/* ===== A: the record =====
   The engagement details stop being a sidebar and become the masthead.
   On a 244-word page the structured facts are most of what there is, so
   they get the typographic weight instead of a 180px aside. */
.a-record { display: grid; grid-template-columns: repeat(auto-fit, minmax(190px, 1fr));
  gap: 0; border-top: 1px solid var(--ink); margin-top: clamp(30px, 3.4vw, 46px); }
.a-record > div { padding: 18px clamp(14px, 1.6vw, 24px) 20px 0; border-right: 1px solid var(--line); }
.a-record > div:last-child { border-right: 0; }
.a-record dt { font-family: var(--font-body); font-size: var(--fs-small); font-weight: 600;
  letter-spacing: 0.1em; text-transform: uppercase; color: var(--muted); }
.a-record dd { font-family: var(--font-display); font-weight: 500; font-size: var(--fs-h4);
  line-height: 1.26; color: var(--ink); margin: 8px 0 0; }
.a-figs { display: grid; grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
  gap: clamp(16px, 2vw, 28px); margin-top: clamp(30px, 3.4vw, 46px);
  padding-top: 26px; border-top: 1px solid var(--line); }
.a-fig-n { font-family: var(--font-display); font-weight: 500;
  font-variant-numeric: tabular-nums; font-size: clamp(2rem, 1.5rem + 1.8vw, 2.9rem);
  line-height: 1; letter-spacing: -0.03em; color: var(--ink); display: block; }
.a-fig-w { font-size: var(--fs-small); font-weight: 600; line-height: 1.4; color: var(--ink);
  display: block; margin-top: 10px; }
.a-fig-t { font-size: var(--fs-small); color: var(--muted); display: block; margin-top: 6px; }

/* ===== B: the arc =====
   Three labelled beats, derived from what every page has. The labels do
   the storytelling when the prose cannot. */
.b-beat { display: grid; grid-template-columns: 7rem minmax(0, 1fr); gap: clamp(20px, 3vw, 48px);
  padding: clamp(32px, 3.6vw, 56px) 0; border-top: 1px solid var(--line); align-items: start; }
.b-beat-k { position: sticky; top: calc(var(--nav-h) + 20px); }
.b-beat-n { font-family: var(--font-display); font-weight: 400;
  font-variant-numeric: tabular-nums; font-size: var(--fs-h2); line-height: 1;
  color: var(--coral-deep); display: block; }
.b-beat-l { font-family: var(--font-body); font-size: var(--fs-small); font-weight: 600;
  letter-spacing: 0.1em; text-transform: uppercase; color: var(--muted); display: block;
  margin-top: 10px; }
.b-body > * + * { margin-top: clamp(24px, 2.8vw, 36px); }
.b-meta { display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
  gap: 18px clamp(18px, 2vw, 32px); margin: 0; }
.b-meta dt { font-family: var(--font-body); font-size: var(--fs-small); font-weight: 600;
  letter-spacing: 0.09em; text-transform: uppercase; color: var(--muted); }
.b-meta dd { font-size: var(--fs-body); line-height: 1.45; color: var(--ink); margin: 5px 0 0; }
.b-figs { display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
  gap: clamp(16px, 2vw, 26px); }
.b-fig-n { font-family: var(--font-display); font-weight: 500;
  font-variant-numeric: tabular-nums; font-size: clamp(1.9rem, 1.5rem + 1.5vw, 2.6rem);
  line-height: 1; letter-spacing: -0.03em; color: var(--ink); display: block; }

/* ===== C: the feature =====
   Magazine treatment. Engaging through typography alone, which is the
   only lever that does not need more content. */
.c-open { padding: clamp(44px, 5.6vw, 96px) 0 0; }
.c-h1 { font-family: var(--font-display); font-weight: 400;
  font-size: clamp(2.75rem, 1.9rem + 3.4vw, 5rem); line-height: 1.04; letter-spacing: -0.025em;
  color: var(--ink); margin: 16px 0 0; max-width: 16ch; text-wrap: balance; }
.c-deck { font-size: clamp(1.25rem, 1.1rem + 0.6vw, 1.5rem); line-height: 1.5; color: var(--body);
  margin: 26px 0 0; max-width: 34em; }
.c-rule { border: 0; border-top: 1px solid var(--ink); margin: clamp(32px, 3.6vw, 52px) 0 0; }
.c-meta-row { display: flex; flex-wrap: wrap; gap: 8px clamp(20px, 3vw, 44px); margin-top: 18px; }
.c-meta-row div { font-size: var(--fs-small); color: var(--muted); }
.c-meta-row b { color: var(--ink); font-weight: 600; }
.c-body { max-width: 68ch; }
.c-body > .cs-p:first-of-type::first-line { font-variant-caps: small-caps;
  letter-spacing: 0.02em; }
.c-pull { margin: clamp(34px, 3.8vw, 56px) 0; padding: 0 0 0 clamp(20px, 2.4vw, 32px);
  border-left: 3px solid var(--lavender-mark); max-width: 30ch; }
.c-pull p { font-family: var(--font-display); font-weight: 400; font-size: var(--fs-h3);
  line-height: 1.26; color: var(--ink); margin: 0; }
.c-figs { display: grid; grid-template-columns: repeat(auto-fit, minmax(170px, 1fr));
  gap: clamp(18px, 2.4vw, 34px); margin: clamp(34px, 3.8vw, 56px) 0;
  padding: 26px 0; border-top: 1px solid var(--ink); border-bottom: 1px solid var(--line); }
.c-fig-n { font-family: var(--font-display); font-weight: 500;
  font-variant-numeric: tabular-nums; font-size: clamp(2.1rem, 1.6rem + 2vw, 3.25rem);
  line-height: 1; letter-spacing: -0.03em; color: var(--ink); display: block; }

@media (max-width: 860px) {
  .a-record > div { border-right: 0; border-bottom: 1px solid var(--line); padding-right: 0; }
  .a-record > div:last-child { border-bottom: 0; }
  .b-beat { grid-template-columns: 1fr; gap: 14px; }
  .b-beat-k { position: static; display: flex; align-items: baseline; gap: 14px; }
  .b-beat-l { margin-top: 0; }
}
'''


# ------------------------------------------------------------------ parts

def paras(items, cls='cs-p', indent=8):
    sp = ' ' * indent
    return '\n'.join('%s<p class="%s">%s</p>' % (sp, cls, p) for p in items)


def calls(items, indent=8):
    if not items:
        return ''
    sp = ' ' * indent
    rows = '\n'.join('%s  <li><h3 class="cs-h3">%s</h3><p>%s</p></li>' % (sp, h, b)
                     for h, b in items)
    return '%s<ul class="cs-calls">\n%s\n%s</ul>' % (sp, rows, sp)


def section_html(s, indent=8):
    bits = []
    if s['h']:
        bits.append('%s<h2 class="cs-h2">%s</h2>' % (' ' * indent, s['h']))
    if s['paras']:
        bits.append(paras(s['paras'], indent=indent))
    if s['calls']:
        bits.append(calls(s['calls'], indent=indent))
    return '\n'.join(bits)


def pull_quote(d):
    """Lift an already-emphasised phrase. Never writes a new one."""
    for s in d['sections']:
        for p in s['paras']:
            m = re.search(r'<strong>(.*?)</strong>', p, re.S)
            if m:
                t = re.sub(r'<[^>]+>', '', m.group(1)).strip()
                if 40 < len(t) < 180:
                    return t
    return ''


def render(slug, title, label, note, body):
    nav, foot = shell.blocks()
    html = concepts.PAGE.format(title=title, css=CSS, body=body,
                                nav=concepts.aura() + '\n' + nav, foot=foot,
                                label=label, note=note, bodycls='')
    path = os.path.join(OUT, slug + '.html')
    open(path, 'w').write(html)
    return path


# =================================================================== A
def option_a(d, tag):
    record = '\n'.join('        <div><dt>%s</dt><dd>%s</dd></div>' % (k, v) for k, v in d['meta'])
    figs = ''
    if d['figures']:
        cells = '\n'.join('''        <div>
          <span class="a-fig-n">%s</span>
          <span class="a-fig-w">%s</span>%s
        </div>''' % (n, w, '\n          <span class="a-fig-t">%s</span>' % t if t else '')
            for n, w, t in d['figures'])
        figs = '      <div class="a-figs">\n%s\n      </div>' % cells
        if d['fig_note']:
            figs += '\n      <p class="cs-p" style="font-size:var(--fs-small);color:var(--muted);' \
                    'margin-top:18px;max-width:72ch">%s</p>' % d['fig_note']
    secs = '\n'.join('''    <section class="cs cs-sec">
      <div class="cs-narrow">
%s
      </div>
    </section>''' % section_html(s, 8) for s in d['sections'])

    body = '''    <section class="cs" style="padding-top:clamp(40px,5vw,72px)">
      <a class="cst-back" href="/projects">All case studies</a>
      <p class="cs-eyebrow cs-eyebrow-coral">%s</p>
      <h1 class="cs-h1" style="max-width:20ch">%s</h1>
      <p class="cs-deck cs-narrow">%s</p>
      <dl class="a-record">
%s
      </dl>
%s
    </section>

%s

%s
%s
''' % (d['cat'], d['h1'], d['deck'], record, figs, secs,
       concepts.shell_related(), concepts.CTA_BLOCK)
    return render('cs-a-%s' % tag, 'Option A &#8212; the record (%s)' % tag, 'Option A &#183; the record',
                  'The engagement meta carries the page instead of sitting in a sidebar. '
                  'Rendered on <strong>%s</strong>, %d words.' % (d['slug'], d['words']), body)


# =================================================================== B
def option_b(d, tag):
    """Three labelled beats, built from what every page has."""
    meta = '\n'.join('          <div><dt>%s</dt><dd>%s</dd></div>' % (k, v) for k, v in d['meta'])
    beat1 = '        <p class="cs-p">%s</p>\n        <dl class="b-meta">\n%s\n        </dl>' \
            % (d['deck'], meta)

    secs = d['sections']
    # the last section is the outcome beat when there is more than one
    work, changed = (secs[:-1], secs[-1:]) if len(secs) > 1 else (secs, [])
    # On a one-section page the deck is often also that section's opening
    # line, and beat 01 already carries the deck. Drop the duplicate.
    import copy as _copy
    work = [_copy.deepcopy(w) for w in work]
    dflat = re.sub(r'<[^>]+>', '', d['deck']).strip().lower()
    for w in work:
        w['paras'] = [x for x in w['paras']
                      if re.sub(r'<[^>]+>', '', x).strip().lower() != dflat]
        if w['paras'] and dflat and re.sub(r'<[^>]+>', '', w['paras'][0]).strip().lower()\
                .startswith(dflat):
            cut = len(d['deck'])
            w['paras'][0] = w['paras'][0][cut:].lstrip()
    beat2 = '\n'.join(section_html(s, 8) for s in work) or \
            '        <p class="cs-p">%s</p>' % d['deck']
    b3 = []
    if d['figures']:
        cells = '\n'.join('''          <div>
            <span class="b-fig-n">%s</span>
            <span class="a-fig-w">%s</span>%s
          </div>''' % (n, w, '\n            <span class="a-fig-t">%s</span>' % t if t else '')
            for n, w, t in d['figures'])
        b3.append('        <div class="b-figs">\n%s\n        </div>' % cells)
        if d['fig_note']:
            b3.append('        <p class="cs-p" style="font-size:var(--fs-small);'
                      'color:var(--muted)">%s</p>' % d['fig_note'])
    b3 += [section_html(s, 8) for s in changed]
    beat3 = '\n'.join(b3)

    def beat(n, label, inner):
        return '''      <div class="b-beat">
        <div class="b-beat-k">
          <span class="b-beat-n">%s</span>
          <span class="b-beat-l">%s</span>
        </div>
        <div class="b-body">
%s
        </div>
      </div>''' % (n, label, inner)

    beats = [beat('01', 'The situation', beat1), beat('02', 'The work', beat2)]
    if beat3.strip():
        beats.append(beat('03', 'What changed', beat3))

    body = '''    <section class="cs" style="padding-top:clamp(40px,5vw,72px)">
      <a class="cst-back" href="/projects">All case studies</a>
      <p class="cs-eyebrow cs-eyebrow-coral">%s</p>
      <h1 class="cs-h1" style="max-width:20ch">%s</h1>
    </section>

    <section class="cs" style="margin-top:clamp(30px,3.4vw,48px)">
%s
    </section>

%s
%s
''' % (d['cat'], d['h1'], '\n'.join(beats), concepts.shell_related(), concepts.CTA_BLOCK)
    return render('cs-b-%s' % tag, 'Option B &#8212; the arc (%s)' % tag, 'Option B &#183; the arc',
                  'Three labelled beats, so the story is visible even when the prose is short. '
                  'Rendered on <strong>%s</strong>, %d words.' % (d['slug'], d['words']), body)


# =================================================================== C
def option_c(d, tag):
    meta_row = '\n'.join('        <div>%s &nbsp;<b>%s</b></div>' % (k, v) for k, v in d['meta'])
    pull = pull_quote(d)
    figs = ''
    if d['figures']:
        cells = '\n'.join('''        <div>
          <span class="c-fig-n">%s</span>
          <span class="a-fig-w">%s</span>%s
        </div>''' % (n, w, '\n          <span class="a-fig-t">%s</span>' % t if t else '')
            for n, w, t in d['figures'])
        figs = '      <div class="c-figs">\n%s\n      </div>' % cells

    secs = d['sections']
    half = max(1, len(secs) // 2)
    first = '\n'.join(section_html(s, 8) for s in secs[:half])
    rest = '\n'.join(section_html(s, 8) for s in secs[half:])
    pull_html = ('      <figure class="c-pull"><p>&#8220;%s&#8221;</p></figure>' % pull) if pull else ''

    body = '''    <section class="cs c-open">
      <a class="cst-back" href="/projects">All case studies</a>
      <p class="cs-eyebrow cs-eyebrow-coral">%s</p>
      <h1 class="c-h1">%s</h1>
      <p class="c-deck">%s</p>
      <hr class="c-rule">
      <div class="c-meta-row">
%s
      </div>
    </section>

    <section class="cs cs-sec">
      <div class="c-body">
%s
      </div>
%s
%s
      <div class="c-body">
%s
      </div>
    </section>

%s
%s
''' % (d['cat'], d['h1'], d['deck'], meta_row, first, pull_html, figs, rest,
       concepts.shell_related(), concepts.CTA_BLOCK)
    return render('cs-c-%s' % tag, 'Option C &#8212; the feature (%s)' % tag,
                  'Option C &#183; the feature',
                  'Magazine typography: a large opening, a pull-quote lifted from the page&#8217;s '
                  'own emphasis, figures as a wide break. Rendered on <strong>%s</strong>, '
                  '%d words.' % (d['slug'], d['words']), body)


def main():
    built = []
    for slug, tag in [(LONG, 'long'), (SHORT, 'short')]:
        d = anycopy.load(slug)
        for fn in (option_a, option_b, option_c):
            built.append((fn(d, tag), d['words']))
    print('%-28s %6s  %s' % ('file', 'words', 'source'))
    for path, w in built:
        txt = open(path).read()
        flat = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ',
                                          txt[txt.index('<main'):txt.index('</main>')]))
        print('%-28s %6d  (source page %d words)' % (os.path.basename(path), len(flat.split()), w))


if __name__ == '__main__':
    main()
