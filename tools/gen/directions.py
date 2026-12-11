"""Three directions for the flagship, built from the live copy.

Amber, 2026-12-11: "Give me a few different designs. I shared some
better ones and you've lost all the elements and it doesn't tell a
story."

Both halves of that are fair, and both are fixed here rather than
argued with:

LOST ELEMENTS. The two references she supplied carried devices that got
diluted or dropped over the course of the night -- the numbered circle
badges on the timeline, the labelled comparison columns with their
direction markers, the asymmetric work grid, the results panel with its
note inside, the dark reflection band. Each one is back in at least one
direction below, built on our tokens.

NO STORY. Every earlier concept was written from the condensed content
in concepts.py and silently lost about 320 of the best words, including
a whole section. Nothing here writes its own copy: it all comes from
livecopy.load(), which reads the live page. main() asserts that every
key line survives into every direction, so this cannot happen again.

  F  The brief      -- her CSS reference, done properly on our system
  G  The narrative  -- a reading column, story order, figures breaking out
  H  The dossier    -- a margin column of evidence beside one column of prose

Output goes to mockups/, which _redirects forces to 404. Nothing is
deployed.

Run from tools/gen/.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shell
import concepts
import livecopy

ROOT = concepts.ROOT
OUT = concepts.OUT
C = livecopy.load()

CSS = '''
.dx { max-width: 1180px; margin: 0 auto; padding: 0 clamp(20px, 4vw, 48px); }
.dx-eyebrow { font-family: var(--font-body); font-size: var(--fs-eyebrow); font-weight: 600;
  letter-spacing: 0.12em; text-transform: uppercase; color: var(--muted); margin: 0; }
.dx-eyebrow-coral { color: var(--coral-deep); }
.dx-h1 { font-family: var(--font-display); font-weight: 400; font-size: var(--fs-h1);
  line-height: 1.1; letter-spacing: -0.015em; color: var(--ink); margin: 14px 0 0;
  text-wrap: balance; }
.dx-deck { font-size: var(--fs-intro); line-height: 1.55; color: var(--body);
  margin: 20px 0 0; max-width: 36em; }
.dx-h2 { font-family: var(--font-display); font-weight: 400; font-size: var(--fs-h2);
  line-height: 1.18; letter-spacing: -0.01em; color: var(--ink); margin: 10px 0 0;
  text-wrap: balance; }
.dx-h2 em { font-style: italic; }
.dx-h3 { font-family: var(--font-display); font-weight: 500; font-size: var(--fs-h4);
  line-height: 1.24; color: var(--ink); margin: 0; }
.dx-p { font-size: var(--fs-body); line-height: 1.68; color: var(--body); margin: 0; }
.dx-p + .dx-p { margin-top: 16px; }
.dx-p strong { color: var(--ink); font-weight: 600; }
.dx-sec { padding: clamp(46px, 5.4vw, 86px) 0 0; }
.dx-measure { max-width: 68ch; }
.dx-small { font-size: var(--fs-small); line-height: 1.55; color: var(--muted); }
.dx-link { display: inline-block; font-size: var(--fs-small); font-weight: 600;
  color: var(--coral-deep); text-decoration: underline;
  text-decoration-color: rgba(184, 53, 74, 0.34); text-underline-offset: 4px; }

/* ---------- shared: the engagement meta on a rule ---------- */
.dx-meta { border-left: 1px solid var(--line); padding-left: clamp(20px, 2vw, 28px); margin: 0; }
.dx-meta > div { margin-top: 16px; }
.dx-meta dt { font-family: var(--font-body); font-size: var(--fs-small); font-weight: 600;
  letter-spacing: 0.09em; text-transform: uppercase; color: var(--muted); }
.dx-meta dd { font-size: var(--fs-small); font-weight: 500; line-height: 1.45; color: var(--ink);
  margin: 4px 0 0; }

/* ---------- shared: figures ---------- */
.dx-fig-n { font-family: var(--font-display); font-weight: 500;
  font-variant-numeric: tabular-nums; letter-spacing: -0.03em; color: var(--ink);
  line-height: 1; font-size: clamp(2rem, 1.5rem + 1.8vw, 2.9rem); }
.dx-fig-w { font-size: var(--fs-small); font-weight: 600; line-height: 1.4; color: var(--ink); }
.dx-fig-t { font-size: var(--fs-small); line-height: 1.5; color: var(--muted); }

/* ========== F: the brief ========== */
/* Her reference's results panel: one container, hairline dividers, and
   the caveat inside it rather than floating underneath. */
.f-res { background: rgba(255, 255, 255, 0.52); border: 1px solid var(--line);
  border-radius: var(--radius); padding: clamp(22px, 2.4vw, 32px); margin-top: clamp(28px, 3vw, 40px); }
.f-res-head { display: flex; justify-content: space-between; gap: 20px; padding-bottom: 18px;
  border-bottom: 1px solid var(--line); }
.f-res-grid { display: grid; grid-template-columns: repeat(4, 1fr); padding-top: 22px; }
.f-res-grid > div { padding: 0 clamp(14px, 1.6vw, 24px); border-left: 1px solid var(--line);
  display: flex; flex-direction: column; gap: 8px; }
.f-res-grid > div:first-child { border-left: 0; padding-left: 0; }
.f-res-note { font-size: var(--fs-small); line-height: 1.6; color: var(--muted); margin: 22px 0 0; }
/* Her numbered circle badges, sitting on the rule. */
.f-rail { display: grid; grid-template-columns: repeat(3, 1fr); gap: clamp(18px, 2vw, 30px);
  border-top: 1px solid var(--line); margin: clamp(32px, 3.6vw, 48px) 0 0; padding: 0;
  list-style: none; }
.f-rail li { position: relative; padding-top: 34px; }
.f-rail-dot { position: absolute; top: -14px; left: 0; width: 28px; height: 28px;
  border-radius: 50%; background: var(--lavender-mark); color: #FFF; display: grid;
  place-items: center; font-family: var(--font-body); font-size: 12px; font-weight: 600;
  box-shadow: 0 0 0 4px var(--bg); }
.f-split { display: grid; grid-template-columns: 5fr 7fr; gap: clamp(28px, 4vw, 64px);
  align-items: start; }
/* Her asymmetric work grid: two wide, three narrow. */
.f-grid { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr));
  gap: clamp(14px, 1.6vw, 20px); margin-top: clamp(26px, 3vw, 40px); }
.f-card { grid-column: span 2; background: var(--bg-raised); border: 1px solid var(--line);
  border-radius: 16px; padding: clamp(22px, 2.2vw, 30px); display: flex; flex-direction: column;
  min-width: 0; }
.f-card-wide { grid-column: span 3; }
.f-card-n { font-family: var(--font-body); font-size: var(--fs-small); font-weight: 700;
  font-variant-numeric: tabular-nums; letter-spacing: 0.1em; color: var(--coral-deep);
  margin-bottom: 12px; display: block; }
.f-card .dx-h3 { margin-bottom: 12px; }
.f-card .dx-p { font-size: 1rem; line-height: 1.6; }
/* Her comparison: one panel, both columns labelled, a direction marker. */
.f-cmp { background: var(--bg-raised); border: 1px solid var(--line); border-radius: var(--radius);
  padding: 4px clamp(20px, 2.4vw, 32px); margin-top: clamp(26px, 3vw, 40px); }
.f-cmp-head, .f-cmp-row { display: grid; grid-template-columns: 1fr 1fr;
  gap: clamp(20px, 3vw, 44px); padding: 18px 0; border-bottom: 1px solid var(--line); }
.f-cmp-row:last-child { border-bottom: 0; }
.f-cmp-head span { font-family: var(--font-body); font-size: var(--fs-small); font-weight: 600;
  letter-spacing: 0.1em; text-transform: uppercase; color: var(--muted); }
.f-cmp-row > span { font-size: var(--fs-body); line-height: 1.5; color: var(--muted); }
.f-cmp-row > span:last-child { color: var(--ink); font-weight: 600; display: flex; gap: 12px; }
.f-cmp-row i { color: var(--coral-deep); font-style: normal; flex: none; }
/* Her dark reflection band. */
.f-reflect { background: var(--ink); border-radius: var(--radius);
  padding: clamp(44px, 5vw, 76px) clamp(26px, 3.4vw, 56px); text-align: center;
  margin-top: clamp(40px, 5vw, 76px); }
.f-reflect .dx-eyebrow { color: rgba(251, 213, 228, 0.9); }
.f-reflect p + p { margin-top: 18px; }
.f-reflect-q { font-family: var(--font-display); font-weight: 400;
  font-size: clamp(1.5rem, 1.1rem + 1.7vw, 2.25rem); line-height: 1.26; color: var(--on-ink);
  margin: 16px auto 0; max-width: 46ch; text-wrap: balance; }
.f-duo { display: grid; grid-template-columns: 1fr 1fr; gap: clamp(26px, 3.4vw, 52px);
  margin-top: clamp(26px, 3vw, 40px); }
.f-duo ul { list-style: none; margin: 12px 0 0; padding: 0; }
.f-duo li { border-top: 1px solid var(--line); padding: 11px 0; font-size: var(--fs-body);
  color: var(--body); }

/* ========== G: the narrative ========== */
.g-col { max-width: 72ch; }
.g-hero { display: grid; grid-template-columns: 1.1fr 0.9fr; gap: clamp(28px, 4vw, 64px);
  align-items: start; padding-top: clamp(40px, 5vw, 72px); }
.g-lede-n { font-family: var(--font-display); font-weight: 500;
  font-variant-numeric: tabular-nums; font-size: clamp(3rem, 2.2rem + 3vw, 4.75rem);
  line-height: 0.96; letter-spacing: -0.03em; color: var(--ink); margin: 0; }
.g-ws { list-style: none; margin: clamp(26px, 3vw, 40px) 0 0; padding: 0; counter-reset: g; }
.g-ws > li { display: grid; grid-template-columns: 3.5rem 1fr; gap: clamp(16px, 2vw, 28px);
  padding: clamp(22px, 2.4vw, 32px) 0; border-top: 1px solid var(--line); }
.g-ws-n { font-family: var(--font-display); font-weight: 400;
  font-variant-numeric: tabular-nums; font-size: var(--fs-h3); line-height: 1.1;
  color: var(--coral-deep); }
.g-ws .dx-h3 { margin-bottom: 12px; }
.g-break { margin-top: clamp(32px, 3.6vw, 48px); }
.g-figs { display: grid; grid-template-columns: repeat(4, 1fr); gap: clamp(16px, 2vw, 28px); }
.g-figs > div { display: flex; flex-direction: column; gap: 8px; }
.g-ba { list-style: none; margin: clamp(24px, 2.8vw, 36px) 0 0; padding: 0; max-width: 860px; }
.g-ba li { display: grid; grid-template-columns: 1fr 1fr; gap: clamp(20px, 3vw, 40px);
  padding: 15px 0; border-top: 1px solid var(--line); font-size: var(--fs-body);
  line-height: 1.5; }
.g-ba li > span:first-child { color: var(--muted); }
.g-ba li > span:last-child { color: var(--ink); font-weight: 600; }
.g-ba-head { display: grid; grid-template-columns: 1fr 1fr; gap: clamp(20px, 3vw, 40px);
  font-family: var(--font-body); font-size: var(--fs-small); font-weight: 600;
  letter-spacing: 0.1em; text-transform: uppercase; color: var(--muted); }
.g-duo { display: grid; grid-template-columns: 1fr 1fr; gap: clamp(26px, 3.4vw, 52px);
  margin-top: clamp(24px, 2.8vw, 36px); }
.g-duo ul { list-style: none; margin: 12px 0 0; padding: 0; }
.g-duo li { border-top: 1px solid var(--line); padding: 11px 0; font-size: var(--fs-body);
  color: var(--body); }
.g-quote { max-width: 46ch; margin: clamp(40px, 5vw, 72px) auto 0; text-align: center; }
.g-quote p { font-family: var(--font-display); font-weight: 400;
  font-size: clamp(1.5rem, 1.1rem + 1.7vw, 2.25rem); line-height: 1.26; color: var(--ink);
  margin: 0; text-wrap: balance; }
.g-quote p + p { margin-top: 18px; font-size: var(--fs-intro); color: var(--body);
  font-family: var(--font-body); line-height: 1.5; }

/* ========== H: the dossier ========== */
/* One column of prose with a margin column of evidence beside it. */
.h-grid { display: grid; grid-template-columns: 220px minmax(0, 1fr); gap: clamp(28px, 4vw, 72px);
  align-items: start; }
.h-margin { position: sticky; top: calc(var(--nav-h) + 24px); }
.h-margin .dx-eyebrow { margin-bottom: 14px; }
.h-note { border-top: 1px solid var(--line); padding: 14px 0 0; margin-top: 14px; }
.h-note dt { font-family: var(--font-body); font-size: var(--fs-small); font-weight: 600;
  letter-spacing: 0.09em; text-transform: uppercase; color: var(--muted); }
.h-note dd { font-size: var(--fs-small); line-height: 1.45; color: var(--ink); margin: 4px 0 0; }
.h-body { max-width: 70ch; }
.h-chapter + .h-chapter { margin-top: clamp(40px, 4.6vw, 72px); }
.h-ws { list-style: none; margin: clamp(22px, 2.6vw, 34px) 0 0; padding: 0; }
.h-ws > li { padding: clamp(20px, 2.2vw, 28px) 0; border-top: 1px solid var(--line); }
.h-ws-k { display: flex; align-items: baseline; gap: 14px; margin-bottom: 12px; }
.h-ws-n { font-family: var(--font-body); font-size: var(--fs-small); font-weight: 700;
  font-variant-numeric: tabular-nums; letter-spacing: 0.1em; color: var(--coral-deep); }
.h-figs { display: grid; gap: 20px; }
.h-figs > div { border-top: 1px solid var(--line); padding-top: 14px; display: flex;
  flex-direction: column; gap: 6px; }
.h-figs .dx-fig-n { font-size: clamp(1.75rem, 1.4rem + 1.2vw, 2.25rem); }
.h-ba { list-style: none; margin: clamp(22px, 2.6vw, 34px) 0 0; padding: 0; }
.h-ba li { padding: 15px 0; border-top: 1px solid var(--line); font-size: var(--fs-body);
  line-height: 1.5; color: var(--ink); display: flex; gap: 14px; }
.h-ba li i { color: var(--coral-deep); font-style: normal; flex: none; }
.h-ba li s { color: var(--muted); text-decoration-color: rgba(82, 75, 67, 0.4); }
.h-duo { display: grid; grid-template-columns: 1fr 1fr; gap: clamp(24px, 3vw, 44px);
  margin-top: clamp(22px, 2.6vw, 34px); }
.h-duo ul { list-style: none; margin: 10px 0 0; padding: 0; }
.h-duo li { border-top: 1px solid var(--line); padding: 10px 0; font-size: var(--fs-body);
  color: var(--body); }
.h-quote { border-left: 2px solid var(--lavender-mark); padding-left: clamp(20px, 2.4vw, 32px);
  margin-top: clamp(36px, 4vw, 60px); }
.h-quote p { font-family: var(--font-display); font-weight: 400; font-size: var(--fs-h3);
  line-height: 1.3; color: var(--ink); margin: 0; }
.h-quote p + p { margin-top: 14px; font-size: var(--fs-body); font-family: var(--font-body);
  color: var(--body); line-height: 1.6; }

@media (max-width: 1000px) {
  .f-res-grid { grid-template-columns: 1fr 1fr; gap: 26px 0; }
  .f-res-grid > div:nth-child(3) { border-left: 0; padding-left: 0; }
  .f-card, .f-card-wide { grid-column: span 3; }
  .g-figs { grid-template-columns: 1fr 1fr; }
  .h-grid { grid-template-columns: 1fr; }
  .h-margin { position: static; }
}
@media (max-width: 860px) {
  .f-split, .f-duo, .g-duo, .h-duo { grid-template-columns: 1fr; gap: 24px; }
  .f-rail { grid-template-columns: 1fr; border-top: 0; gap: 22px; }
  .f-rail li { padding: 0 0 0 40px; border-left: 1px solid var(--line); }
  .f-rail-dot { top: 0; left: -14px; }
  .f-cmp-head, .f-cmp-row { grid-template-columns: 1fr; gap: 8px; }
  .f-cmp-head span:first-child { display: none; }
  .g-hero { grid-template-columns: 1fr; gap: 30px; }
  .g-ba li, .g-ba-head { grid-template-columns: 1fr; gap: 6px; }
  .g-ws > li { grid-template-columns: 1fr; gap: 10px; }
}
@media (max-width: 620px) {
  .f-res-grid, .g-figs { grid-template-columns: 1fr; gap: 24px; }
  .f-res-grid > div { border-left: 0; padding-left: 0; }
  .f-card, .f-card-wide { grid-column: span 6; }
}
'''


# ------------------------------------------------------------------ parts

def meta_dl(cls='dx-meta'):
    rows = '\n'.join('        <div><dt>%s</dt><dd>%s</dd></div>' % (k, v) for k, v in C['meta'])
    return '      <dl class="%s">\n%s\n      </dl>' % (cls, rows)


def paras(items, cls='dx-p', indent=8):
    sp = ' ' * indent
    return '\n'.join('%s<p class="%s">%s</p>' % (sp, cls, p) for p in items)


def chapter(cid):
    return next(c for c in C['chapters'] if c['id'] == cid)


def figures(wrap_cls, n_cls='dx-fig-n'):
    return '\n'.join('''        <div>
          <span class="%s">%s</span>
          <span class="dx-fig-w">%s</span>
          <span class="dx-fig-t">%s</span>
        </div>''' % (n_cls, n, w, t) for n, w, t in C['results'])


LADDER = concepts.LADDER
REL = concepts.shell_related()
CTA = concepts.CTA_BLOCK


def render(slug, title, label, note, body):
    nav, foot = shell.blocks()
    html = concepts.PAGE.format(title=title, css=CSS, body=body,
                                nav=concepts.aura() + '\n' + nav, foot=foot,
                                label=label, note=note, bodycls='')
    path = os.path.join(OUT, slug + '.html')
    open(path, 'w').write(html)
    return path


# =================================================================== F
def direction_f():
    ov, role, appr, trans, cap, lead = (chapter(x) for x in
        ['overview', 'role', 'approach', 'transformation', 'capability', 'leadership'])
    rail = '\n'.join('''        <li>
          <span class="f-rail-dot" aria-hidden="true">%d</span>
          <span class="dx-eyebrow">%s</span>
          <span class="dx-h3" style="margin-top:6px;display:block">%s</span>
          <span class="dx-small" style="display:block;margin-top:8px">%s</span>
        </li>''' % (i + 1, w, r, t) for i, (w, r, t) in enumerate(LADDER))
    cards = []
    for i, w in enumerate(C['workstreams']):
        wide = ' f-card-wide' if i < 2 else ''
        cards.append('''        <article class="f-card%s">
          <span class="f-card-n">%s</span>
          <h3 class="dx-h3">%s</h3>
%s
        </article>''' % (wide, w['n'], w['h'], paras(w['paras'], indent=10)))
    cmp_rows = '\n'.join('''        <div class="f-cmp-row">
          <span>%s</span>
          <span><i aria-hidden="true">&rarr;</i>%s</span>
        </div>''' % (a, b) for a, b in C['ba'])
    duo = '\n'.join('''        <div>
          <h3 class="dx-h3">%s</h3>
          <p class="dx-small" style="margin-top:6px">%s</p>
          <ul>%s</ul>
        </div>''' % (d['h'], d['sub'], ''.join('<li>%s</li>' % i for i in d['items']))
        for d in C['duo'])

    body = '''    <section class="dx">
      <div class="f-split" style="padding-top:clamp(40px,5vw,72px)">
        <div>
          <a class="cst-back" href="/projects">All case studies</a>
          <p class="dx-eyebrow dx-eyebrow-coral">%s</p>
          <h1 class="dx-h1">%s</h1>
          <p class="dx-deck">%s</p>
        </div>
%s
      </div>
      <div class="f-res">
        <div class="f-res-head">
          <span class="dx-eyebrow">Selected outcomes</span>
          <span class="dx-eyebrow">Dec 2023 &#8211; present</span>
        </div>
        <div class="f-res-grid">
%s
        </div>
        <p class="f-res-note">%s</p>
      </div>
    </section>

    <section class="dx dx-sec"><div class="f-split">
      <div><p class="dx-eyebrow">The context</p><h2 class="dx-h2">%s</h2></div>
      <div>%s</div>
    </div></section>

    <section class="dx dx-sec"><div class="f-split">
      <div><p class="dx-eyebrow">Leadership</p><h2 class="dx-h2">%s</h2></div>
      <div>%s</div>
    </div>
      <ol class="f-rail">
%s
      </ol>
    </section>

    <section class="dx dx-sec">
      <p class="dx-eyebrow">What I built</p>
      <h2 class="dx-h2">%s</h2>
      <div class="f-grid">
%s
      </div>
    </section>

    <section class="dx dx-sec"><div class="f-split">
      <div><p class="dx-eyebrow">What changed</p><h2 class="dx-h2">%s</h2></div>
      <div>%s</div>
    </div>
      <div class="f-cmp">
        <div class="f-cmp-head"><span>%s</span><span>%s</span></div>
%s
      </div>
    </section>

    <section class="dx dx-sec"><div class="f-split">
      <div><p class="dx-eyebrow">Why it matters</p><h2 class="dx-h2">%s</h2></div>
      <div>%s</div>
    </div></section>

    <section class="dx dx-sec"><div class="f-split">
      <div><p class="dx-eyebrow">Leading it</p><h2 class="dx-h2">%s</h2></div>
      <div>%s</div>
    </div>
      <div class="f-duo">
%s
      </div>
    </section>

    <section class="dx">
      <div class="f-reflect">
        <p class="dx-eyebrow">The reflection</p>
%s
      </div>
    </section>

%s
%s
''' % (C['cat'], C['h1'], C['deck'], meta_dl(), figures('f'), C['results_note'],
       ov['heading'], paras(ov['paras'], indent=6),
       role['heading'], paras(role['paras'], indent=6), rail,
       appr['heading'], '\n'.join(cards),
       trans['heading'], paras(trans['paras'], indent=6),
       C['ba_heads'][0], C['ba_heads'][1], cmp_rows,
       cap['heading'], paras(cap['paras'], indent=6),
       lead['heading'], paras(lead['paras'], indent=6), duo,
       paras(C['quote'], cls='f-reflect-q', indent=8), REL, CTA)
    return render('direction-f', 'Direction F &#8212; the brief', 'Direction F',
                  'Amber&#8217;s CSS reference, rebuilt on our tokens: results panel, numbered '
                  'rail, asymmetric work grid, labelled comparison, dark reflection.', body)


# =================================================================== G
def direction_g():
    ov, role, appr, trans, cap, lead = (chapter(x) for x in
        ['overview', 'role', 'approach', 'transformation', 'capability', 'leadership'])
    n0, w0, t0 = C['results'][0]
    rest = C['results'][1:]
    ws = '\n'.join('''        <li>
          <span class="g-ws-n">%s</span>
          <div>
            <h3 class="dx-h3">%s</h3>
%s
          </div>
        </li>''' % (w['n'], w['h'], paras(w['paras'], indent=12)) for w in C['workstreams'])
    figs = '\n'.join('''          <div>
            <span class="dx-fig-n">%s</span>
            <span class="dx-fig-w">%s</span>
            <span class="dx-fig-t">%s</span>
          </div>''' % (n, w, t) for n, w, t in rest)
    ba = '\n'.join('        <li><span>%s</span><span>%s</span></li>' % (a, b) for a, b in C['ba'])
    rail = '\n'.join('''        <li>
          <span class="dx-eyebrow">%s</span>
          <span class="dx-h3" style="margin-top:6px;display:block">%s</span>
          <span class="dx-small" style="display:block;margin-top:8px">%s</span>
        </li>''' % (w, r, t) for w, r, t in LADDER)
    duo = '\n'.join('''        <div>
          <h3 class="dx-h3">%s</h3>
          <p class="dx-small" style="margin-top:6px">%s</p>
          <ul>%s</ul>
        </div>''' % (d['h'], d['sub'], ''.join('<li>%s</li>' % i for i in d['items']))
        for d in C['duo'])

    body = '''    <section class="dx">
      <div class="g-hero">
        <div>
          <a class="cst-back" href="/projects">All case studies</a>
          <p class="dx-eyebrow dx-eyebrow-coral">%s</p>
          <h1 class="dx-h1">%s</h1>
          <p class="dx-deck">%s</p>
        </div>
        <div>
          <p class="g-lede-n">%s</p>
          <p class="dx-fig-w" style="margin-top:12px;font-size:var(--fs-body)">%s</p>
          <p class="dx-fig-t" style="margin-top:8px">%s</p>
%s
        </div>
      </div>
    </section>

%s

    <section class="dx dx-sec" id="context">
      <p class="dx-eyebrow">The context</p>
      <h2 class="dx-h2" style="max-width:24ch">%s</h2>
      <div class="g-col" style="margin-top:20px">%s</div>
    </section>

    <section class="dx dx-sec" id="role">
      <p class="dx-eyebrow">Leadership</p>
      <h2 class="dx-h2" style="max-width:24ch">%s</h2>
      <div class="g-col" style="margin-top:20px">%s</div>
      <ol class="f-rail" style="grid-template-columns:repeat(3,1fr)">
%s
      </ol>
    </section>

    <section class="dx dx-sec" id="built">
      <p class="dx-eyebrow">What I built</p>
      <h2 class="dx-h2" style="max-width:24ch">%s</h2>
      <ol class="g-ws">
%s
      </ol>
    </section>

    <section class="dx dx-sec" id="changed">
      <p class="dx-eyebrow">What changed</p>
      <h2 class="dx-h2" style="max-width:24ch">%s</h2>
      <div class="g-col" style="margin-top:20px">%s</div>
      <div class="g-break">
        <div class="g-figs">
%s
        </div>
        <p class="dx-small" style="margin-top:20px;max-width:72ch">%s</p>
      </div>
      <div class="g-break">
        <div class="g-ba-head"><span>%s</span><span>%s</span></div>
        <ul class="g-ba">
%s
        </ul>
      </div>
    </section>

    <section class="dx dx-sec">
      <p class="dx-eyebrow">Why it matters</p>
      <h2 class="dx-h2" style="max-width:26ch">%s</h2>
      <div class="g-col" style="margin-top:20px">%s</div>
    </section>

    <section class="dx dx-sec">
      <p class="dx-eyebrow">Leading it</p>
      <h2 class="dx-h2" style="max-width:26ch">%s</h2>
      <div class="g-col" style="margin-top:20px">%s</div>
      <div class="g-duo">
%s
      </div>
    </section>

    <section class="dx dx-sec">
      <figure class="g-quote">
        <p class="dx-eyebrow" style="text-align:center">The reflection</p>
%s
      </figure>
    </section>

%s
%s
''' % (C['cat'], C['h1'], C['deck'], n0, w0, t0, meta_dl('dx-meta" style="margin-top:28px;'),
       nav_bar(),
       ov['heading'], paras(ov['paras'], indent=8),
       role['heading'], paras(role['paras'], indent=8), rail,
       appr['heading'], ws,
       trans['heading'], paras(trans['paras'], indent=8), figs, C['results_note'],
       C['ba_heads'][0], C['ba_heads'][1], ba,
       cap['heading'], paras(cap['paras'], indent=8),
       lead['heading'], paras(lead['paras'], indent=8), duo,
       paras(C['quote'], cls='', indent=8), REL, CTA)
    return render('direction-g', 'Direction G &#8212; the narrative', 'Direction G',
                  'A reading column in story order, with the figures breaking out wide. '
                  'All of the live copy, none of the panels.', body)


def nav_bar():
    items = '\n'.join('          <li><a href="#%s">%s</a></li>' % (h, t) for h, t in
                      [('context', 'The context'), ('role', 'Leadership'),
                       ('built', 'What I built'), ('changed', 'What changed')])
    return '''    <nav class="cst-nav" aria-label="Case study sections">
      <div class="wrap">
        <ul>
%s
        </ul>
      </div>
    </nav>''' % items


# =================================================================== H
def direction_h():
    """The dossier: one column of prose, a margin column of evidence.

    Genuinely different from F and G rather than a third arrangement of
    the same blocks. The margin carries the engagement meta, the four
    figures and the section label, and it sticks while the prose
    scrolls, so the evidence is beside the claim rather than after it.
    """
    ov, role, appr, trans, cap, lead = (chapter(x) for x in
        ['overview', 'role', 'approach', 'transformation', 'capability', 'leadership'])
    ws = '\n'.join('''          <li>
            <div class="h-ws-k"><span class="h-ws-n">%s</span>
              <h3 class="dx-h3">%s</h3></div>
%s
          </li>''' % (w['n'], w['h'], paras(w['paras'], indent=12)) for w in C['workstreams'])
    figs = '\n'.join('''          <div>
            <span class="dx-fig-n">%s</span>
            <span class="dx-fig-w">%s</span>
            <span class="dx-fig-t">%s</span>
          </div>''' % (n, w, t) for n, w, t in C['results'])
    ba = '\n'.join('          <li><i aria-hidden="true">&rarr;</i><span><s>%s</s> &nbsp;%s</span></li>'
                   % (a, b) for a, b in C['ba'])
    rail = '\n'.join('''          <div class="h-note"><dt>%s</dt><dd>%s</dd>
            <dd class="dx-small" style="margin-top:4px">%s</dd></div>'''
                     % (w, r, t) for w, r, t in LADDER)
    duo = '\n'.join('''          <div>
            <h3 class="dx-h3">%s</h3>
            <p class="dx-small" style="margin-top:6px">%s</p>
            <ul>%s</ul>
          </div>''' % (d['h'], d['sub'], ''.join('<li>%s</li>' % i for i in d['items']))
        for d in C['duo'])
    ch = lambda c, eyebrow: '''        <div class="h-chapter">
          <p class="dx-eyebrow">%s</p>
          <h2 class="dx-h2" style="max-width:26ch">%s</h2>
          <div style="margin-top:18px">%s</div>
        </div>''' % (eyebrow, c['heading'], paras(c['paras'], indent=12))

    body = '''    <section class="dx">
      <div style="padding-top:clamp(40px,5vw,72px);max-width:34em">
        <a class="cst-back" href="/projects">All case studies</a>
        <p class="dx-eyebrow dx-eyebrow-coral">%s</p>
        <h1 class="dx-h1">%s</h1>
        <p class="dx-deck">%s</p>
      </div>
    </section>

%s

    <section class="dx dx-sec">
      <div class="h-grid">
        <aside class="h-margin">
          <p class="dx-eyebrow">The engagement</p>
%s
          <p class="dx-eyebrow" style="margin-top:30px">Outcomes</p>
          <div class="h-figs" style="margin-top:12px">
%s
          </div>
          <p class="dx-small" style="margin-top:16px">%s</p>
          <p class="dx-eyebrow" style="margin-top:30px">The progression</p>
%s
        </aside>

        <div class="h-body">
%s
%s
          <div class="h-chapter">
            <p class="dx-eyebrow">What I built</p>
            <h2 class="dx-h2" style="max-width:26ch">%s</h2>
            <ol class="h-ws">
%s
            </ol>
          </div>
%s
          <div class="h-chapter">
            <p class="dx-eyebrow">The direction of travel</p>
            <ul class="h-ba">
%s
            </ul>
          </div>
%s
          <div class="h-chapter">
            <p class="dx-eyebrow">Leading it</p>
            <h2 class="dx-h2" style="max-width:26ch">%s</h2>
            <div style="margin-top:18px">%s</div>
            <div class="h-duo">
%s
            </div>
          </div>
          <figure class="h-quote">
%s
          </figure>
        </div>
      </div>
    </section>

%s
%s
''' % (C['cat'], C['h1'], C['deck'], nav_bar(),
       '\n'.join('          <div class="h-note"><dt>%s</dt><dd>%s</dd></div>' % (k, v)
                 for k, v in C['meta']),
       figs, C['results_note'], rail,
       ch(ov, 'The context'), ch(role, 'Leadership'),
       appr['heading'], ws,
       ch(trans, 'What changed'), ba, ch(cap, 'Why it matters'),
       lead['heading'], paras(lead['paras'], indent=12), duo,
       paras(C['quote'], cls='', indent=12), REL, CTA)
    return render('direction-h', 'Direction H &#8212; the dossier', 'Direction H',
                  'One column of prose with a sticky margin of evidence beside it: the meta, '
                  'the figures and the progression stay in view while the argument scrolls.', body)


# ---------------------------------------------------------------- verify

# The lines that went missing last time. If a direction drops one, the
# build fails rather than shipping a quieter page.
MUST_SURVIVE = [
    'Growth puts weight on the parts of a function nobody looks at',
    'A function rebuilt while things are going well is a planning exercise',
    'Most of my attention goes to the conditions around the work',
    'A model written alone is a document',
    'People develop inside roles that have somewhere to go',
    'Leading the function. Staying close to the work',
    'the person who would run it every day shaped the thing',
    'marketing budgets get cut when nobody outside marketing can explain them',
    'knowing what a thing returns is what makes it safe to stop paying for it',
]


def main():
    import re
    built = [direction_f(), direction_g(), direction_h()]
    live = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ',
                  open(livecopy.SRC).read()))
    print('%-22s %7s  %s' % ('file', 'words', 'missing lines'))
    ok = True
    for path in built:
        txt = open(path).read()
        txt = txt[txt.index('<main'):txt.index('</main>')]
        flat = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', txt))
        missing = [m for m in MUST_SURVIVE if m.lower() not in flat.lower()]
        if missing:
            ok = False
        print('%-22s %7d  %s' % (os.path.basename(path), len(flat.split()),
                                 'none' if not missing else '; '.join(m[:40] for m in missing)))
    print('\nlive page words: %d' % len(live.split()))
    if not ok:
        raise SystemExit('a direction dropped copy that must survive')


if __name__ == '__main__':
    main()
