"""The case study component kit, and the flagship assembled from it.

Amber supplied two HTML exports from Google Stitch, 2026-12-10, with the
brief: "Treat this HTML as a creative design reference, not
production-ready code... Identify the strongest design patterns within
the export and adapt them to my existing website. Preserve my existing
design system."

So nothing here is copied. Every pattern worth taking is rebuilt on our
own tokens, our own fonts, our own radii and our own spacing, and the
export's generated Material 3 palette, Tailwind CDN, Commissioner /
Crimson Pro / Spline Sans Mono stack, Material Symbols icon font and
`data-stitch-*` attributes are all left behind. What was taken, what was
modified and what was rejected is recorded in
plans/stitch-export-evaluation-2026-12-10.md.

TWO OUTPUTS:

  mockups/components.html   each component in isolation, with its spec
  mockups/concept-d.html    the flagship assembled from them

The components are prefixed `kit-` in the prototype on purpose. Fifty-odd
`cst-*` names are already live in styles.css (`.cst-ba` among them), so
shipping these under their production names before Amber approves them
would collide with the real template. The production name for each is in
its spec card, and the rename happens at adoption, not before.

Output goes to mockups/, which _redirects forces to 404 and robots.txt
disallows. Nothing is deployed until Amber approves a direction.

Run from tools/gen/.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shell
import concepts

ROOT = concepts.ROOT
OUT = concepts.OUT


# ---------------------------------------------------------------- content
# Taken from concepts.py, which took it from the live page. Not one word
# or figure is new: the brief is about composition, and the five approved
# PERQ figures carry their period labels wherever they appear.

H1 = concepts.H1
DECK = concepts.DECK
EYEBROW = concepts.EYEBROW
LADDER = concepts.LADDER
BA = concepts.BA
INSIGHT = concepts.INSIGHT
INSIGHT_BODY = concepts.INSIGHT_BODY
CLOSE = concepts.CLOSE
RESULTS_NOTE = concepts.RESULTS_NOTE

# The hero figure and the three supporting ones. The export's strongest
# single idea: lead with the result, and fold the engagement meta into
# the same object instead of stacking two strips.
LEDE_FIG = ('421%', 'year-over-year growth in marketing-sourced new customer bookings',
            'through October 15, 2026, against the equivalent 2025 period')

FIGS = [('2.6x', 'median marketing-sourced new customer booking value', '2025 to 2026', 'peach'),
        ('119%', 'more organic MQLs', '2025', 'blush'),
        ('30%', 'forecast year-over-year reduction in professional services spending',
         '2026 forecast', 'sage')]

LEDE_META = [('Context', 'Senior in-house marketing leadership'),
             ('Scope', 'The whole marketing function'),
             ('Period', 'December 2023 to present'),
             ('Focus', 'Organizational design, operating model, marketing intelligence, '
              'investment planning')]

ROLE_BODY = [
    'I joined in December 2023 as Director of Demand Generation, initially focused on acquisition '
    'strategy, pipeline generation and marketing performance.',
    'As the organization evolved, my responsibilities expanded to encompass the broader marketing '
    'function. This required reevaluating how the team was structured, how resources were '
    'allocated, how performance was measured and how marketing supported the '
    'company&#8217;s commercial objectives.',
    '<strong>The challenge was not simply to produce more marketing. It was to build a function '
    'capable of supporting the business through changing priorities and resource '
    'constraints.</strong>']

# Three stated areas and two evidenced ones. This is the export's second
# good idea and the one that finally kills five identical rows: a card
# means the area is described, a panel means it carries evidence. The
# distinction is the content's, not a decoration — which is also why 03
# is a card. See the note in the spec sheet.
PILLARS = [
    ('01', 'Business strategy and investment planning',
     '<strong>Start from the business plan, not the marketing plan.</strong> The first question was '
     'where the company intended to be, and what it would need from marketing to get there.',
     'I direct the annual marketing budget: resource allocation, forecasting and scenario-based '
     'financial planning, argued in the same language as every other commercial case.'),
    ('03', 'Organizational design and people development',
     'I drew the roles the function would need at the next stage, then worked out which of them '
     'existed, which could be grown into, and which had to be brought in.',
     'The function was rebuilt that way, designing the roles and developing the talent inside the '
     'budget that already existed rather than against a case for a bigger one.'),
    ('04', 'Marketing operations and infrastructure',
     'How the work actually moves: who decides, what gets written down, and what the team can hand '
     'on without a meeting.',
     '<strong>A function that only runs when a particular person is in the room has a '
     'ceiling.</strong> The operating model is what takes that ceiling off.'),
]

APP_BODY = [
    'One place to read performance, with the age of every figure visible, so a quarter can be set '
    'against the same quarter two years back.',
    'I started from the decisions rather than from the data, then <strong>designed and built the '
    'application myself, a feature at a time.</strong> It supports historical benchmarking, '
    'attribution analysis and investment decisions.']

COMM_BODY = [
    'Full-funnel demand generation, brand positioning, product launches, website strategy and the '
    'CRM work underneath all of it.',
    'With Sales, <strong>targeted account-based campaigns and outbound sequences</strong> aimed at '
    'new customer acquisition and at cross-sell and upsell into the existing base. Those three '
    'motions start from different places and close on different timelines, and running them as one '
    'program is how marketing reports a healthy number Sales does not recognize.']

COMM_FIGS = [('80%', 'of new customers sourced by marketing', '2026 to date'),
             ('80% / 50%', 'more paid search conversions, at half the cost per conversion', '')]

ART_HREF = '/business-intelligence-demo.mp4'
ART_POSTER = '/business-intelligence-poster.webp'
ART_CAPTION = ('An illustrative mock-up of a marketing intelligence application. The company, the '
               'screens and the figures in it are invented.')

CHANGED_LEAD = ('Those commercial gains only stuck because the function underneath changed shape. '
                '<strong>Instead of relying on individual heroics,</strong> the team moved to one '
                'shared operating model, one source of performance truth, and a budget argued in '
                'the same language as every other commercial case.')


# -------------------------------------------------------------------- CSS
# Every value below resolves to a token already in styles.css. The one
# thing this file adds is composition.

CSS = '''
/* ===== shared ===== */
.kit-wrap { max-width: 1180px; margin: 0 auto; padding: 0 clamp(20px, 4vw, 48px); }
.kit-eyebrow { font-family: var(--font-body); font-size: var(--fs-eyebrow); font-weight: 600;
  letter-spacing: 0.12em; text-transform: uppercase; color: var(--muted); line-height: 1.5;
  margin: 0; }
.kit-eyebrow-coral { color: var(--coral-deep); }

/* ===== 1. kit-lede — results-led hero ===== */
.kit-lede { display: grid; grid-template-columns: 1.08fr 0.92fr; gap: clamp(28px, 4vw, 64px);
  align-items: start; padding: clamp(40px, 5vw, 76px) 0 clamp(28px, 3.4vw, 48px); }
.kit-lede-h1 { font-family: var(--font-display); font-weight: 400; font-size: var(--fs-h1);
  line-height: 1.1; letter-spacing: -0.015em; color: var(--ink); margin: 14px 0 0;
  text-wrap: balance; }
.kit-lede-deck { font-size: var(--fs-intro); line-height: 1.55; color: var(--body);
  margin: 20px 0 0; max-width: 34em; }
.kit-lede-card { background: var(--bg-raised); border: 1px solid var(--line);
  border-radius: var(--radius); padding: clamp(24px, 2.6vw, 34px); }
.kit-lede-n { font-family: var(--font-display); font-weight: 500; font-variant-numeric: tabular-nums;
  font-size: clamp(3.25rem, 2.4rem + 3.6vw, 5.5rem); line-height: 0.96; letter-spacing: -0.03em;
  color: var(--ink); margin: 0; }
.kit-lede-w { font-size: var(--fs-h4); line-height: 1.4; color: var(--ink); margin: 12px 0 0; }
.kit-lede-when { font-size: var(--fs-small); line-height: 1.5; color: var(--muted); margin: 8px 0 0; }
.kit-lede-dl { margin: 22px 0 0; padding-top: 20px; border-top: 1px solid var(--line);
  display: grid; gap: 12px; }
.kit-lede-dl > div { display: grid; grid-template-columns: 5.5rem 1fr; gap: 14px;
  align-items: baseline; }
.kit-lede-dl dt { font-family: var(--font-body); font-size: var(--fs-small); font-weight: 600;
  letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); margin: 0; }
.kit-lede-dl dd { font-size: var(--fs-small); line-height: 1.5; color: var(--body); margin: 0; }

/* ===== 2. kit-figs — pastel performance metric cards ===== */
.kit-figs { display: grid; grid-template-columns: repeat(3, 1fr); gap: clamp(14px, 1.6vw, 22px); }
.kit-fig { border-radius: 16px; padding: clamp(20px, 2vw, 28px); display: flex;
  flex-direction: column; justify-content: space-between; gap: 18px; }
.kit-fig-peach  { background: var(--peach); }
.kit-fig-blush  { background: var(--blush); }
.kit-fig-sage   { background: var(--sage); }
.kit-fig-n { font-family: var(--font-display); font-weight: 500; font-variant-numeric: tabular-nums;
  font-size: clamp(2rem, 1.6rem + 1.6vw, 2.75rem); line-height: 1; letter-spacing: -0.02em;
  color: var(--ink); margin: 0; }
.kit-fig-w { font-size: var(--fs-body); line-height: 1.45; color: var(--ink); margin: 10px 0 0; }
.kit-fig-when { font-size: var(--fs-small); color: var(--muted); margin: 0; }
.kit-figs-note { font-size: var(--fs-small); line-height: 1.6; color: var(--muted);
  margin: 16px 0 0; max-width: 62em; }

/* ===== 3. kit-ladder — leadership progression timeline ===== */
.kit-ladder { list-style: none; margin: 0; padding: 0 0 0 30px; position: relative;
  display: grid; gap: clamp(22px, 2.4vw, 34px); }
.kit-ladder::before { content: ""; position: absolute; left: 4px; top: 7px; bottom: 7px;
  width: 1px; background: var(--line); }
.kit-ladder li { position: relative; }
.kit-ladder li::before { content: ""; position: absolute; left: -30px; top: 5px; width: 9px;
  height: 9px; border-radius: 50%; background: var(--lavender-mark);
  box-shadow: 0 0 0 4px var(--kit-ladder-ring, var(--bg)); }
.kit-ladder-when { display: block; font-family: var(--font-body); font-size: var(--fs-small);
  font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase; color: var(--muted); }
.kit-ladder-role { display: block; font-family: var(--font-display); font-weight: 500;
  font-size: var(--fs-h4); line-height: 1.3; color: var(--ink); margin-top: 4px; }
.kit-ladder-what { display: block; font-size: var(--fs-small); line-height: 1.55;
  color: var(--body); margin-top: 6px; max-width: 42em; }

/* ===== 4. kit-split — editorial split section ===== */
.kit-split { display: grid; grid-template-columns: 5fr 7fr; gap: clamp(28px, 4vw, 64px);
  align-items: start; }
.kit-split-h { font-family: var(--font-display); font-weight: 400; font-size: var(--fs-h2);
  line-height: 1.18; letter-spacing: -0.01em; color: var(--ink); margin: 10px 0 0;
  text-wrap: balance; }
.kit-split-h em { font-style: italic; }
.kit-split-body > p { font-size: var(--fs-body); line-height: 1.68; color: var(--body); margin: 0; }
.kit-split-body > p + p { margin-top: 18px; }
.kit-split-body strong { color: var(--ink); font-weight: 600; }

/* ===== 5. kit-pillars / kit-feat — strategic workstreams ===== */
.kit-stream-head { display: flex; align-items: flex-end; justify-content: space-between;
  gap: 24px; flex-wrap: wrap; }
.kit-jump { display: flex; align-items: center; gap: 6px; list-style: none; margin: 0; padding: 0; }
.kit-jump a { display: inline-block; font-family: var(--font-body); font-size: var(--fs-small);
  font-weight: 600; font-variant-numeric: tabular-nums; letter-spacing: 0.04em;
  color: var(--muted); text-decoration: none; padding: 5px 11px; border-radius: 14px;
  background: rgba(255, 255, 255, 0.6); border: 1px solid var(--line);
  transition: color 150ms var(--ease), border-color 150ms var(--ease); }
.kit-jump a:hover, .kit-jump a:focus-visible { color: var(--coral-deep);
  border-color: rgba(184, 53, 74, 0.34); }

.kit-pillars { display: grid; grid-template-columns: repeat(3, 1fr); gap: clamp(16px, 1.8vw, 24px);
  margin-top: clamp(26px, 3vw, 40px); }
.kit-pillar { background: var(--bg-raised); border: 1px solid var(--line); border-radius: 16px;
  padding: clamp(22px, 2.2vw, 30px); }
.kit-pillar-top { display: flex; align-items: baseline; gap: 12px; }
.kit-pillar-n { font-family: var(--font-body); font-size: var(--fs-small); font-weight: 700;
  font-variant-numeric: tabular-nums; letter-spacing: 0.08em; color: var(--coral-deep); }
.kit-pillar-h { font-family: var(--font-display); font-weight: 500; font-size: var(--fs-h4);
  line-height: 1.26; color: var(--ink); margin: 0; }
.kit-pillar p { font-size: var(--fs-body); line-height: 1.62; color: var(--body); margin: 14px 0 0; }
.kit-pillar strong { color: var(--ink); font-weight: 600; }

.kit-feat { border-radius: var(--radius); padding: clamp(26px, 3vw, 44px);
  margin-top: clamp(16px, 1.8vw, 24px); display: grid;
  grid-template-columns: 1fr 1fr; gap: clamp(26px, 3.4vw, 52px); align-items: center; }
.kit-feat-lav { background: var(--lavender); }
.kit-feat-sage { background: var(--sage); }
.kit-feat-kicker { display: flex; align-items: baseline; gap: 12px; }
.kit-feat-h { font-family: var(--font-display); font-weight: 500; font-size: var(--fs-h3);
  line-height: 1.22; color: var(--ink); margin: 12px 0 0; text-wrap: balance; }
.kit-feat p { font-size: var(--fs-body); line-height: 1.66; color: var(--body); margin: 16px 0 0; }
.kit-feat strong { color: var(--ink); font-weight: 600; }
.kit-feat-link { display: inline-block; margin-top: 18px; font-size: var(--fs-small);
  font-weight: 600; color: var(--coral-deep); text-decoration: underline;
  text-decoration-color: rgba(184, 53, 74, 0.34); text-underline-offset: 4px; }
.kit-feat-link:hover { text-decoration-color: var(--coral-deep); }
.kit-feat-actions { margin-top: 22px; display: flex; flex-wrap: wrap; align-items: center;
  gap: 18px; }
.kit-feat-actions .btn { margin: 0; }

/* ===== 6/7. kit-app — application preview, still as trigger ===== */
.kit-app { margin: 0; }
.kit-app a.art-open { display: block; position: relative; padding: 0; border: 1px solid var(--line);
  border-radius: 16px; overflow: hidden; background: var(--bg-raised); line-height: 0;
  box-shadow: var(--shadow-soft); }
.kit-app a.art-open img { display: block; width: 100%; height: auto; aspect-ratio: 16 / 10;
  object-fit: cover; object-position: top left; }
.kit-app-play { position: absolute; left: 14px; bottom: 14px; display: inline-flex;
  align-items: center; gap: 8px; background: var(--bg-raised); border: 1px solid var(--line);
  border-radius: 14px; padding: 8px 14px; font-family: var(--font-body);
  font-size: var(--fs-small); font-weight: 600; color: var(--ink); line-height: 1.2; }
.kit-app-play svg { width: 14px; height: 14px; flex: none; }
.kit-app figcaption { font-size: var(--fs-small); line-height: 1.55; color: var(--muted);
  margin-top: 12px; }

/* ===== kit-pair — figures beside a narrative ===== */
.kit-pair { display: grid; gap: 0; background: rgba(255, 255, 255, 0.52);
  border: 1px solid var(--line); border-radius: 16px; }
.kit-pair > div { display: grid; grid-template-columns: minmax(0, auto) 1fr; gap: 18px;
  align-items: baseline; padding: clamp(16px, 1.8vw, 22px) clamp(18px, 2vw, 26px); }
.kit-pair > div + div { border-top: 1px solid var(--line); }
.kit-pair-n { font-family: var(--font-display); font-weight: 500;
  font-variant-numeric: tabular-nums; font-size: clamp(1.75rem, 1.4rem + 1.4vw, 2.5rem);
  line-height: 1; letter-spacing: -0.02em; color: var(--ink); }
.kit-pair-w { font-size: var(--fs-small); line-height: 1.5; color: var(--body); }
.kit-pair-w span { display: block; color: var(--muted); margin-top: 3px; }

/* ===== 8. kit-ba — before and after ===== */
.kit-ba { display: grid; grid-template-columns: 1fr 1fr; gap: clamp(16px, 1.8vw, 24px);
  align-items: stretch; }
.kit-ba-card { border-radius: var(--radius); padding: clamp(22px, 2.2vw, 30px);
  display: flex; flex-direction: column; }
.kit-ba-was { background: var(--bg-raised); border: 1px solid var(--line); }
.kit-ba-now { background: var(--lavender); }
.kit-ba-card h3 { margin: 0 0 4px; }
.kit-ba-rows { list-style: none; margin: 0; padding: 0; flex: 1; display: grid;
  grid-auto-rows: 1fr; }
.kit-ba-rows li { display: flex; align-items: center; font-size: var(--fs-body);
  line-height: 1.5; padding: 14px 0; border-top: 1px solid var(--line); }
.kit-ba-was .kit-ba-rows li { color: var(--body); }
.kit-ba-now .kit-ba-rows li { color: var(--ink); border-top-color: rgba(46, 42, 39, 0.14); }

/* ===== contained bands ===== */
/* DIGITAL-SYSTEM.md 12a: "Nothing on a case study runs edge to edge
   except .cst-nav". The Stitch export bands its leadership section full
   bleed; here the band is a contained panel so the rule holds and the
   aura stays visible down both margins. */
.kit-band { background: rgba(255, 255, 255, 0.52); border: 1px solid var(--line);
  border-radius: var(--radius); padding: clamp(28px, 3.4vw, 54px); }
.kit-band-lav { background: rgba(218, 212, 245, 0.42); border-color: rgba(133, 121, 201, 0.2); }

.kit-sec { padding: clamp(44px, 5.2vw, 84px) 0 0; }
.kit-sec-tight { padding-top: clamp(28px, 3.2vw, 46px); }
.kit-quote { max-width: 640px; margin: clamp(32px, 4vw, 56px) auto 0; }

/* ===== responsive ===== */
@media (max-width: 1000px) {
  .kit-lede { grid-template-columns: 1fr; gap: 32px; }
  .kit-feat { grid-template-columns: 1fr; gap: 28px; }
  .kit-pillars { grid-template-columns: 1fr 1fr; }
}
@media (max-width: 860px) {
  .kit-split { grid-template-columns: 1fr; gap: 20px; }
  .kit-figs { grid-template-columns: 1fr; }
  .kit-ba { grid-template-columns: 1fr; }
  .kit-ba-rows { grid-auto-rows: auto; }
}
@media (max-width: 620px) {
  .kit-pillars { grid-template-columns: 1fr; }
  .kit-lede-dl > div { grid-template-columns: 1fr; gap: 2px; }
  .kit-stream-head { align-items: flex-start; }
}

/* ===== the spec sheet's own furniture (prototype only) ===== */
.ks-item { padding: clamp(40px, 4.6vw, 72px) 0; border-top: 1px solid var(--line); }
.ks-spec { display: grid; grid-template-columns: 1fr 1fr; gap: 8px 32px;
  margin: 0 0 clamp(26px, 3vw, 40px); }
.ks-spec h2 { font-family: var(--font-display); font-weight: 500; font-size: var(--fs-h3);
  line-height: 1.2; color: var(--ink); margin: 6px 0 0; grid-column: 1; }
.ks-spec .ks-meta { grid-column: 2; grid-row: 1 / span 3; display: grid; gap: 10px;
  align-content: start; padding-top: 4px; }
.ks-spec .ks-meta div { display: grid; grid-template-columns: 6.5rem 1fr; gap: 12px; }
.ks-spec .ks-meta dt { font-family: var(--font-body); font-size: var(--fs-small); font-weight: 600;
  letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); }
.ks-spec .ks-meta dd { font-size: var(--fs-small); line-height: 1.5; color: var(--body);
  margin: 0; font-family: var(--font-body); }
.ks-spec .ks-meta code { font-family: ui-monospace, SFMono-Regular, Menlo, monospace;
  font-size: 0.9em; }
.ks-spec > p { grid-column: 1; font-size: var(--fs-body); line-height: 1.62; color: var(--body);
  margin: 12px 0 0; max-width: 40em; }
.ks-stage { background: var(--bg); border: 1px dashed rgba(46, 42, 39, 0.18);
  border-radius: var(--radius); padding: clamp(22px, 2.6vw, 40px); }
.ks-stage-plain { background: none; border: none; padding: 0; }
.ks-intro { padding: clamp(44px, 5vw, 80px) 0 clamp(8px, 1vw, 16px); }
.ks-intro h1 { font-family: var(--font-display); font-weight: 400; font-size: var(--fs-h1);
  line-height: 1.12; color: var(--ink); margin: 14px 0 0; text-wrap: balance; }
.ks-intro p { font-size: var(--fs-intro); line-height: 1.55; color: var(--body);
  margin: 20px 0 0; max-width: 40em; }
.ks-flag { background: rgba(252, 228, 196, 0.5); border: 1px solid rgba(215, 179, 107, 0.5);
  border-radius: 16px; padding: 18px 22px; margin: 26px 0 0; }
.ks-flag p { font-size: var(--fs-small); line-height: 1.6; color: var(--body); margin: 0;
  max-width: none; }
.ks-flag p + p { margin-top: 10px; }
.ks-flag strong { color: var(--ink); }
@media (max-width: 860px) {
  .ks-spec { grid-template-columns: 1fr; }
  .ks-spec .ks-meta { grid-column: 1; grid-row: auto; padding-top: 14px; }
}
'''


# ------------------------------------------------------------- components
# One function per component. The spec sheet and the assembled page both
# call these, so a component cannot drift between the two.

def paras(items, cls='', indent=6):
    sp = ' ' * indent
    c = ' class="%s"' % cls if cls else ''
    return '\n'.join('%s<p%s>%s</p>' % (sp, c, p) for p in items)


def lede(back='/projects'):
    """1. Results-led case study hero."""
    rows = '\n'.join(
        '          <div><dt>%s</dt><dd>%s</dd></div>' % (k, v) for k, v in LEDE_META)
    n, w, when = LEDE_FIG
    return '''      <div class="kit-lede">
        <div>
          <a class="cst-back" href="%s">All case studies</a>
          <p class="kit-eyebrow kit-eyebrow-coral">%s</p>
          <h1 class="kit-lede-h1">%s</h1>
          <p class="kit-lede-deck">%s</p>
        </div>
        <div class="kit-lede-card">
          <p class="kit-lede-n">%s</p>
          <p class="kit-lede-w">%s</p>
          <p class="kit-lede-when">%s</p>
          <dl class="kit-lede-dl">
%s
          </dl>
        </div>
      </div>''' % (back, EYEBROW, H1, DECK, n, w, when, rows)


def figs(note=True):
    """2. Pastel performance metric cards."""
    cards = '\n'.join('''        <div class="kit-fig kit-fig-%s">
          <div>
            <p class="kit-fig-n">%s</p>
            <p class="kit-fig-w">%s</p>
          </div>
          <p class="kit-fig-when">%s</p>
        </div>''' % (tint, n, w, when) for n, w, when, tint in FIGS)
    out = '      <div class="kit-figs">\n%s\n      </div>' % cards
    if note:
        out += '\n      <p class="kit-figs-note">%s</p>' % RESULTS_NOTE
    return out


def ladder():
    """3. Leadership progression timeline."""
    items = '\n'.join('''          <li>
            <span class="kit-ladder-when">%s</span>
            <span class="kit-ladder-role">%s</span>
            <span class="kit-ladder-what">%s</span>
          </li>''' % (when, role, what) for when, role, what in LADDER)
    return '        <ul class="kit-ladder">\n%s\n        </ul>' % items


def split(eyebrow, heading, body, hid=None):
    """4. Editorial split section."""
    idattr = ' id="%s"' % hid if hid else ''
    return '''      <div class="kit-split">
        <div>
          <p class="kit-eyebrow">%s</p>
          <h2%s class="kit-split-h">%s</h2>
        </div>
        <div class="kit-split-body">
%s
        </div>
      </div>''' % (eyebrow, idattr, heading, paras(body, indent=10))


def app_preview():
    """7. Application preview — the still is the trigger."""
    return '''        <figure class="kit-app">
          <a class="art-open" href="%s" data-caption="%s" data-poster="%s">
            <img src="%s" alt="A view of the marketing intelligence application."
                 width="1280" height="800" loading="lazy" decoding="async">
            <span class="kit-app-play"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor"
              stroke-width="1.5" aria-hidden="true"><path d="M8 5.5v13l11-6.5z"/></svg>See the
              application</span>
          </a>
          <figcaption>%s</figcaption>
        </figure>''' % (ART_HREF, ART_CAPTION, ART_POSTER, ART_POSTER, ART_CAPTION)


def pillars(jump=True):
    """5a. The three stated workstreams."""
    cards = '\n'.join('''        <article class="kit-pillar" id="area-%s">
          <div class="kit-pillar-top">
            <span class="kit-pillar-n">%s</span>
            <h3 class="kit-pillar-h">%s</h3>
          </div>
          <p>%s</p>
          <p>%s</p>
        </article>''' % (n, n, h, a, b) for n, h, a, b in PILLARS)
    return '      <div class="kit-pillars">\n%s\n      </div>' % cards


def feat_app():
    """5b. The evidenced workstream: the application."""
    return '''      <article class="kit-feat kit-feat-lav" id="area-02">
        <div>
          <div class="kit-feat-kicker">
            <span class="kit-pillar-n">02</span>
            <span class="kit-eyebrow">Built, not commissioned</span>
          </div>
          <h3 class="kit-feat-h">Marketing intelligence and application development</h3>
%s
          <a class="kit-feat-link" href="/projects/business-intelligence">Read the case study on
            the application</a>
        </div>
%s
      </article>''' % (paras(APP_BODY, indent=10), app_preview())


def feat_comm():
    """5c. The evidenced workstream: the commercial result."""
    rows = '\n'.join('''          <div>
            <span class="kit-pair-n">%s</span>
            <span class="kit-pair-w">%s%s</span>
          </div>''' % (n, w, '<span>%s</span>' % when if when else '')
                     for n, w, when in COMM_FIGS)
    return '''      <article class="kit-feat kit-feat-sage" id="area-05">
        <div>
          <div class="kit-feat-kicker">
            <span class="kit-pillar-n">05</span>
            <span class="kit-eyebrow">Commercial outcome</span>
          </div>
          <h3 class="kit-feat-h">Commercial strategy and execution</h3>
%s
          <a class="kit-feat-link" href="/projects/demand-generation-to-revenue">Read the case study
            on connecting demand generation to revenue</a>
        </div>
        <div class="kit-pair">
%s
        </div>
      </article>''' % (paras(COMM_BODY, indent=10), rows)


def before_after():
    """8. Before-and-after comparison, rows paired and aligned."""
    was = '\n'.join('            <li>%s</li>' % a for a, _ in BA)
    now = '\n'.join('            <li>%s</li>' % b for _, b in BA)
    return '''      <div class="kit-ba">
        <article class="kit-ba-card kit-ba-was">
          <h3 class="kit-eyebrow">The starting point</h3>
          <ul class="kit-ba-rows">
%s
          </ul>
        </article>
        <article class="kit-ba-card kit-ba-now">
          <h3 class="kit-eyebrow">The capabilities established</h3>
          <ul class="kit-ba-rows">
%s
          </ul>
        </article>
      </div>''' % (was, now)


def quote():
    return '''      <figure class="quote-card cst-reflect kit-quote">
        <blockquote><p>%s</p></blockquote>
      </figure>''' % CLOSE


def jump_nav():
    items = '\n'.join('          <li><a href="#area-%s">%s</a></li>' % (n, n)
                      for n in ['01', '02', '03', '04', '05'])
    return '        <ul class="kit-jump">\n%s\n        </ul>' % items


# ------------------------------------------------------------------ pages

def render(slug, title, label, note, body):
    nav, foot = shell.blocks()
    html = concepts.PAGE.format(
        title=title, css=CSS, body=body, nav=concepts.aura() + '\n' + nav, foot=foot,
        label=label, note=note, bodycls='')
    path = os.path.join(OUT, slug + '.html')
    open(path, 'w').write(html)
    print('wrote %s  %d chars' % (path, len(html)))


SPEC = [
    dict(
        n='01', name='Results-led case study hero', cls='kit-lede',
        prod='cst-lede', stitch='Adapted',
        why='The export’s strongest idea. The headline figure and the engagement meta become '
            'one object on the right of the hero, instead of a meta row and a separate results '
            'strip further down. A recruiter sees the result and the scope of the role in the '
            'same glance.',
        mods='Figure set in Newsreader at up to 88px rather than the export’s 44px sans — '
             'the display face carries display sizes, and this is the largest number on the page. '
             'The card is a white card on 1px <code>--line</code> with no shadow. The export’s '
             'prominent job title under the H1 is folded into the meta list instead: this page '
             'names no employer, and a VP title at title-lg beside four approved figures narrows '
             'that more than the meta row does.',
        body=lambda: lede(), stage_plain=True),
    dict(
        n='02', name='Pastel performance metric cards', cls='kit-fig',
        prod='cst-figs', stitch='Rejected treatment, kept structure',
        why='The three supporting figures, each with its period label. Equal weight, equal '
            'height, read as a set.',
        mods='The export puts all three on white with a hairline and a shadow. These take peach, '
             'blush and sage at full strength — the pastels are the brand’s own, and an '
             'all-white strip is what made the last round read restrained. Figures and labels are '
             '<code>--ink</code>, period labels <code>--muted</code>: the pastels stay fill-only. '
             '16px radius per §8, compact cards inside a grid.',
        body=lambda: figs()),
    dict(
        n='03', name='Leadership progression timeline', cls='kit-ladder',
        prod='cst-ladder', stitch='Adopted',
        why='Three titles in just over two years is the clearest evidence of trajectory on the '
            'page, and a rail with dated stops reads it in one pass where a paragraph does not. '
            'Genuinely new — nothing in the existing system does this.',
        mods='Rail and dots on <code>--line</code> and <code>--lavender-mark</code>. Dates in '
             'Manrope 600, tracked and uppercase, which is the established eyebrow treatment; the '
             'export’s Spline Sans Mono is not in the stack. Roles in Newsreader at '
             '<code>--fs-h4</code>. The dot ring takes the panel colour so the component works on '
             'cream or inside a band.',
        body=lambda: '      <div class="kit-band kit-band-lav" style="--kit-ladder-ring: #F1EEFB">\n'
                     + ladder() + '\n      </div>'),
    dict(
        n='04', name='Editorial split section', cls='kit-split',
        prod='cst-split', stitch='Adopted',
        why='Eyebrow and heading at 5 columns, body at 7. The export leans on this for every '
            'narrative section and it is right: the heading gets to be a statement rather than a '
            'label, and the body keeps a sane measure without a hard max-width.',
        mods='Our type scale throughout. Collapses to one column at 860px, heading first.',
        body=lambda: split('The context', INSIGHT, INSIGHT_BODY)),
    dict(
        n='05', name='Strategic workstreams', cls='kit-pillars / kit-feat',
        prod='cst-areas', stitch='Adapted — this is the fix',
        why='Five areas of work. The brief says not to reproduce five identical numbered rows, '
            'and the export’s own answer is better than mine was: three equal cards for the '
            'areas that are described, and a full-width panel for each area that carries '
            'evidence. The composition now means something — <strong>a card is a claim, a '
            'panel is a claim with proof behind it.</strong>',
        mods='Cards are white on a hairline; panels take lavender (the application) and sage (the '
             'commercial result), which is the two-set colour cap respected: the tint marks '
             'evidence, not category. The numbered chips in the heading row are kept as real '
             'in-page navigation. 03, people development, is a card and not a panel because '
             'there is no verified evidence for it yet — see the note at the top of this '
             'sheet.',
        body=lambda: ('      <div class="kit-stream-head">\n        <div>\n'
                      '          <p class="kit-eyebrow">What I built</p>\n'
                      '          <h2 class="kit-split-h">Building the function</h2>\n'
                      '        </div>\n' + jump_nav() + '\n      </div>\n'
                      + pillars() + '\n' + feat_app() + '\n' + feat_comm())),
    dict(
        n='06', name='Application preview', cls='kit-app',
        prod='cst-app', stitch='Adapted — fabrication removed',
        why='A still of the application that is itself the trigger: it opens the existing '
            'lightbox over the page. Decided this morning that a walkthrough does not sit inline, '
            'and this keeps the thing visible without playing it.',
        mods='<strong>The export’s version cannot ship.</strong> It loads a generated image '
             'from <code>lh3.googleusercontent.com</code> and opens a hand-built modal captioned '
             '“Performance &amp; Investment Workbench” with invented figures in it '
             '(“24h / CRM &amp; spend synced”). That is a fabricated product '
             'interface presented as real work. This uses the one real asset — the '
             'anonymized mock already on the business-intelligence page — with its existing '
             'disclosure caption, and the site’s own lightbox.',
        body=lambda: '      <div style="max-width: 560px">\n' + app_preview() + '\n      </div>'),
    dict(
        n='07', name='Figures beside a narrative', cls='kit-pair',
        prod='cst-pair', stitch='Adapted',
        why='Two figures that belong to one argument, set against the paragraph that explains '
            'them rather than floated off into the results strip. Used inside the commercial '
            'panel above.',
        mods='Warm card at <code>rgba(255,255,255,0.52)</code> per §8, so it reads as a '
             'surface inside a tinted panel rather than a second card.',
        body=lambda: '      <div style="max-width: 520px">\n      <div class="kit-pair">\n' +
                     '\n'.join('''        <div>
          <span class="kit-pair-n">%s</span>
          <span class="kit-pair-w">%s%s</span>
        </div>''' % (n, w, '<span>%s</span>' % when if when else '')
                               for n, w, when in COMM_FIGS) +
                     '\n      </div>\n      </div>'),
    dict(
        n='08', name='Before-and-after comparison', cls='kit-ba',
        prod='cst-ba (replaces the current one)', stitch='Adopted — better than mine',
        why='The starting point against what was established. Two cards, the second tinted, so '
            'the direction of travel is visible before a word is read.',
        mods='The export solves the alignment bug I solved differently and worse. I had merged '
             'the two lists into a single grid, which guaranteed alignment but lost the two '
             'cards. The export keeps two cards and gives each five explicit equal rows, so pairs '
             'cannot drift even when one side wraps to two lines. Adopted as-is, on our radius '
             'and our lavender. Rows unlock and stack at 860px.',
        body=lambda: before_after()),
    dict(
        n='09', name='Related work', cls='cst-rel-panel',
        prod='cst-rel-panel', stitch='Already shipped — convergence',
        why='Contained lavender panel, eyebrow, two cards picked on complementary competency, '
            '“View all case studies” underneath.',
        mods='<strong>No change needed.</strong> The export independently arrived at almost '
             'exactly the component that shipped this morning — same panel, same rounded '
             'tint, same two-card grid, same trailing link. Worth noting as a check on the '
             'existing design rather than a reason to change it.',
        body=lambda: concepts.shell_related(), stage_plain=True),
    dict(
        n='10', name='Closing CTA', cls='cta-band',
        prod='cta-band', stitch='Partly adopted',
        why='The site-wide pre-footer CTA, unchanged on every page that has one.',
        mods='<strong>Nothing to adopt: the export converged on what we already do.</strong> Its '
             'highlight marker behind “comes next” is our <code>.tab-em .tab-butter</code>, '
             'and its dark closing panel is our warm-dark <code>.cta-band</code>, which has been '
             'the pre-footer treatment on every page for weeks. What is left behind is its '
             'palette (<code>#34302B</code> on <code>#A33529</code>, neither of them ours) and '
             'the fake inquiry modal attached to the button — a form that validates nothing '
             'and reports “Note received” to the visitor. The real button goes to '
             '<code>/about#contact</code>.',
        body=lambda: concepts.CTA_BLOCK, stage_plain=True),
]


def spec_sheet():
    out = ['''    <section class="kit-wrap ks-intro">
      <p class="kit-eyebrow kit-eyebrow-coral">Component kit</p>
      <h1>Ten case study components, adapted from the Stitch export</h1>
      <p>Each one rendered at size on the real stylesheet, with what was taken from the export,
        what was changed and why. Nothing here is live.</p>
      <div class="ks-flag">
        <p><strong>Two things the export supplies that I cannot.</strong> It shows a generated
          screenshot of the application hosted on Google&#8217;s CDN, and a hand-built modal of
          invented app screens and figures. Neither can go on the site: one is an image of
          nothing, the other is a fabricated product interface presented as real work. Component
          06 uses the one real asset instead.</p>
        <p><strong>Area 03, people development, is still the weak one.</strong> In this system a
          card means the area is described and a panel means it carries evidence, so 03 is a card.
          The only verified source for it is a single line of your resume. Give me the employee
          development, organizational design or culture work behind it and it graduates to a
          panel, which is where it belongs.</p>
      </div>
    </section>''']
    for s in SPEC:
        stage_cls = 'ks-stage ks-stage-plain' if s.get('stage_plain') else 'ks-stage'
        out.append('''    <section class="kit-wrap ks-item">
      <div class="ks-spec">
        <p class="kit-eyebrow">%s &#183; %s</p>
        <h2>%s</h2>
        <p>%s</p>
        <dl class="ks-meta">
          <div><dt>Prototype</dt><dd><code>.%s</code></dd></div>
          <div><dt>Ships as</dt><dd><code>.%s</code></dd></div>
          <div><dt>Export</dt><dd>%s</dd></div>
          <div><dt>Changed</dt><dd>%s</dd></div>
        </dl>
      </div>
      <div class="%s">
%s
      </div>
    </section>''' % (s['n'], s['stitch'], s['name'], s['why'], s['cls'], s['prod'],
                     s['stitch'], s['mods'], stage_cls, s['body']()))
    return '\n'.join(out)


def concept_d():
    body = '''    <section class="kit-wrap">
%s
    </section>

    <section class="kit-wrap kit-sec-tight" style="padding-bottom: clamp(8px, 1vw, 16px)">
%s
    </section>

%s

    <section class="kit-wrap kit-sec" id="context">
%s
    </section>

    <section class="kit-wrap kit-sec" id="role">
      <div class="kit-band kit-band-lav" style="--kit-ladder-ring: #F1EEFB">
        <div class="kit-split">
          <div>
            <p class="kit-eyebrow">Leadership</p>
            <h2 class="kit-split-h">Evolving the marketing function</h2>
%s
          </div>
          <div>
%s
          </div>
        </div>
      </div>
    </section>

    <section class="kit-wrap kit-sec" id="built">
      <div class="kit-stream-head">
        <div>
          <p class="kit-eyebrow">What I built</p>
          <h2 class="kit-split-h">Building the function</h2>
        </div>
%s
      </div>
%s
%s
%s
    </section>

    <section class="kit-wrap kit-sec" id="changed">
%s
%s
    </section>

    <section class="kit-wrap kit-sec">
%s
    </section>

%s
%s
''' % (lede(), figs(),
       nav_bar(),
       split('The context', INSIGHT, INSIGHT_BODY),
       paras(ROLE_BODY, indent=12), ladder(),
       jump_nav(), pillars(), feat_app(), feat_comm(),
       split('What changed', 'The starting point, and the capabilities established',
             [CHANGED_LEAD]),
       '\n      <div style="margin-top: clamp(26px, 3vw, 40px)">\n' + before_after() +
       '\n      </div>',
       quote(),
       concepts.shell_related(), concepts.CTA_BLOCK)
    render('concept-d', 'Concept D &#8212; the flagship, built from the component kit',
           'Concept D',
           'The flagship assembled from the ten components in '
           '<a href="/mockups/components.html">the kit</a>. Same words and same figures as '
           '<a href="/projects/marketing-function-next-stage">the real case study</a>.',
           body)


def nav_bar():
    items = '\n'.join('          <li><a href="#%s">%s</a></li>' % (h, label) for h, label in
                      [('context', 'The context'), ('role', 'Leadership'),
                       ('built', 'What I built'), ('changed', 'What changed')])
    return '''    <nav class="cst-nav" aria-label="Case study sections">
      <div class="wrap">
        <ul>
%s
        </ul>
      </div>
    </nav>''' % items


def main():
    render('components', 'Case study component kit &#8212; adapted from the Stitch export',
           'Component kit',
           'Ten components adapted from Amber&#8217;s Stitch export onto the real design '
           'system. Nothing here is live.',
           spec_sheet())
    concept_d()


if __name__ == '__main__':
    main()
