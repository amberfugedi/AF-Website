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
import re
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
# The reference accents a phrase of the headline. Same words, one
# clause set in italic -- no copy change.
H1_EM = H1.replace('its next stage of growth',
                   '<em>its next stage of growth</em>')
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

/* ==================================================================
   THE SECOND REFERENCE, 2026-12-10. Amber: "i think there are better
   elements in here." She is right about four of them. Each is rebuilt
   below on our tokens; the reference's own palette (#a83d57 plum,
   #3b3030 near-black, #f0ebe4), its Arial/Georgia stack, its
   6/12/14/24/30px radii and its px type scale are all left behind.
   ================================================================== */

/* ----- kit-res: all four figures in one panel, note inside -----
   Better than four loose cards for one reason: the caveat about the
   whole team is bound to the figures instead of floating under them,
   and the four read as one object. */
.kit-res { background: rgba(255, 255, 255, 0.52); border: 1px solid var(--line);
  border-radius: var(--radius); padding: clamp(22px, 2.4vw, 32px); }
.kit-res-head { display: flex; justify-content: space-between; gap: 20px;
  padding-bottom: 18px; border-bottom: 1px solid var(--line); }
.kit-res-grid { display: grid; grid-template-columns: repeat(4, 1fr); padding-top: 22px; }
.kit-res-grid > div { padding: 0 clamp(14px, 1.6vw, 24px); border-left: 1px solid var(--line);
  display: flex; flex-direction: column; gap: 8px; }
.kit-res-grid > div:first-child { border-left: 0; padding-left: 0; }
.kit-res-n { font-family: var(--font-display); font-weight: 500;
  font-variant-numeric: tabular-nums; font-size: clamp(2rem, 1.5rem + 1.8vw, 2.9rem);
  line-height: 1; letter-spacing: -0.03em; color: var(--ink); }
.kit-res-w { font-size: var(--fs-small); font-weight: 600; line-height: 1.4; color: var(--ink); }
.kit-res-when { font-size: var(--fs-small); line-height: 1.5; color: var(--muted); }
.kit-res-note { font-size: var(--fs-small); line-height: 1.6; color: var(--muted);
  margin: 22px 0 0; }

/* ----- kit-sum: engagement meta on a rule, not in a card ----- */
.kit-sum { border-left: 1px solid var(--line); padding-left: clamp(20px, 2vw, 28px); }
.kit-sum > div { margin-top: 16px; }
.kit-sum dt { font-family: var(--font-body); font-size: var(--fs-small); font-weight: 600;
  letter-spacing: 0.09em; text-transform: uppercase; color: var(--muted); }
.kit-sum dd { font-size: var(--fs-small); font-weight: 500; line-height: 1.45; color: var(--ink);
  margin: 4px 0 0; }

/* ----- kit-rail: the progression across the page, not down it -----
   Three stops is exactly the number that reads better left to right.
   The vertical rail left half the width empty. */
.kit-rail { display: grid; grid-template-columns: repeat(3, 1fr); gap: clamp(18px, 2vw, 30px);
  border-top: 1px solid var(--line); margin: clamp(30px, 3.4vw, 46px) 0 0; padding: 0;
  list-style: none; }
.kit-rail li { position: relative; padding-top: 30px; }
.kit-rail li::before { content: ""; position: absolute; top: -5px; left: 0; width: 9px;
  height: 9px; border-radius: 50%; background: var(--lavender-mark);
  box-shadow: 0 0 0 4px var(--kit-ladder-ring, var(--bg)); }
.kit-rail-when { display: block; font-family: var(--font-body); font-size: var(--fs-small);
  font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase; color: var(--muted); }
.kit-rail-role { display: block; font-family: var(--font-display); font-weight: 500;
  font-size: var(--fs-h4); line-height: 1.26; color: var(--ink); margin-top: 6px; }
.kit-rail-what { display: block; font-size: var(--fs-small); line-height: 1.55;
  color: var(--body); margin-top: 8px; }

/* ----- kit-cmp: the comparison as one panel with labelled columns -----
   The best of the three attempts. Rows span both columns, so a pair
   physically cannot drift; the header keeps both sides labelled; and
   it is one object instead of two cards. */
.kit-cmp { background: var(--bg-raised); border: 1px solid var(--line);
  border-radius: var(--radius); padding: 4px clamp(20px, 2.4vw, 32px); }
.kit-cmp-head, .kit-cmp-row { display: grid; grid-template-columns: 1fr 1fr;
  gap: clamp(20px, 3vw, 44px); padding: 18px 0; border-bottom: 1px solid var(--line); }
.kit-cmp-row:last-child { border-bottom: 0; }
.kit-cmp-head span { font-family: var(--font-body); font-size: var(--fs-small); font-weight: 600;
  letter-spacing: 0.1em; text-transform: uppercase; color: var(--muted); }
.kit-cmp-row > span { font-size: var(--fs-body); line-height: 1.5; }
.kit-cmp-row > span:first-child { color: var(--muted); }
.kit-cmp-row > span:last-child { color: var(--ink); font-weight: 600; display: flex; gap: 12px; }
.kit-cmp-row i { color: var(--coral-deep); font-style: normal; flex: none; }

/* ----- kit-grid: the five areas on an asymmetric editorial grid -----
   Two wide, three narrow. Varied without being five identical rows,
   and it uses two rows where mine used three stacked blocks. The
   spans are assigned by evidence, not by order: the two areas that
   carry proof get the width and the tint. */
.kit-grid { display: grid; grid-template-columns: repeat(6, minmax(0, 1fr));
  gap: clamp(14px, 1.6vw, 20px); margin-top: clamp(28px, 3.2vw, 42px); }
.kit-wc { grid-column: span 2; display: flex; flex-direction: column; min-width: 0;
  background: var(--bg-raised); border: 1px solid var(--line); border-radius: 16px;
  padding: clamp(22px, 2.2vw, 30px); overflow: hidden; }
.kit-wc-wide { grid-column: span 3; }
.kit-wc-lav { background: var(--lavender); border-color: rgba(133, 121, 201, 0.26); }
.kit-wc-sage { background: var(--sage); border-color: rgba(46, 117, 41, 0.22); }
.kit-wc-top { display: flex; align-items: center; justify-content: space-between; gap: 14px;
  margin-bottom: 18px; }
.kit-wc-n { font-family: var(--font-body); font-size: var(--fs-small); font-weight: 700;
  font-variant-numeric: tabular-nums; letter-spacing: 0.1em; color: var(--coral-deep); }
.kit-wc-tag { font-family: var(--font-body); font-size: var(--fs-small); font-weight: 600;
  letter-spacing: 0.1em; text-transform: uppercase; color: var(--muted); }
.kit-wc h3 { font-family: var(--font-display); font-weight: 500; font-size: var(--fs-h4);
  line-height: 1.2; color: var(--ink); margin: 0 0 12px; }
.kit-wc-main { flex: 1; }
.kit-wc-main p { font-size: var(--fs-body); line-height: 1.62; color: var(--body); margin: 0; }
.kit-wc-main p + p { margin-top: 12px; }
.kit-wc-main strong { color: var(--ink); font-weight: 600; }
.kit-wc-link { display: inline-block; font-size: var(--fs-small); font-weight: 600;
  color: var(--coral-deep); margin-top: 16px; text-decoration: underline;
  text-decoration-color: rgba(184, 53, 74, 0.34); text-underline-offset: 4px; }
.kit-wc-link:hover { text-decoration-color: var(--coral-deep); }
.kit-wc-out { border-top: 1px solid var(--line); margin-top: 18px; padding-top: 15px;
  font-size: var(--fs-small); font-weight: 600; line-height: 1.5; color: var(--ink); }
.kit-wc-lav .kit-wc-out, .kit-wc-sage .kit-wc-out { border-top-color: rgba(46, 42, 39, 0.16); }
.kit-wc-out span { display: block; font-family: var(--font-body); font-size: var(--fs-small);
  font-weight: 600; letter-spacing: 0.1em; text-transform: uppercase; color: var(--muted);
  margin-bottom: 7px; }
.kit-wc-out b { font-family: var(--font-display); font-weight: 500;
  font-variant-numeric: tabular-nums; font-size: var(--fs-h3); line-height: 1;
  letter-spacing: -0.02em; display: block; margin-bottom: 5px; }
.kit-wc .kit-app { margin-top: 18px; }
/* The figures inside a tinted card: the warm card reads as a surface
   on the tint, and it is what gives the commercial block enough
   content to sit level with the application block beside it. */
.kit-wc .kit-pair-in { margin-top: 20px; background: rgba(255, 255, 255, 0.62);
  border-color: rgba(46, 42, 39, 0.14); }
.kit-wc .kit-pair-in > div + div { border-top-color: rgba(46, 42, 39, 0.14); }
.kit-wc .kit-pair-in .kit-pair-n { font-size: clamp(1.6rem, 1.3rem + 1.1vw, 2.1rem); }

@media (max-width: 1000px) {
  .kit-grid { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .kit-wc, .kit-wc-wide { grid-column: span 1; }
  .kit-res-grid { grid-template-columns: 1fr 1fr; gap: 26px 0; }
  .kit-res-grid > div:nth-child(3) { border-left: 0; padding-left: 0; }
}
@media (max-width: 860px) {
  .kit-sum { border-left: 0; border-top: 1px solid var(--line); padding: 22px 0 0; }
  .kit-rail { grid-template-columns: 1fr; border-top: 0; gap: 20px; }
  .kit-rail li { padding: 0 0 0 28px; border-left: 1px solid var(--line); }
  .kit-rail li::before { top: 4px; left: -5px; }
  .kit-cmp-head, .kit-cmp-row { grid-template-columns: 1fr; gap: 6px; }
  .kit-cmp-head span:first-child { display: none; }
  .kit-cmp-row > span:first-child { text-decoration: line-through;
    text-decoration-color: rgba(82, 75, 67, 0.4); }
}
@media (max-width: 620px) {
  .kit-grid { grid-template-columns: 1fr; }
  .kit-res-grid { grid-template-columns: 1fr; gap: 24px; }
  .kit-res-grid > div { border-left: 0; padding-left: 0; }
  .kit-res-head { flex-direction: column; gap: 6px; }
}

/* ----- the rest of the second reference -----
   Amber: "You're missing several elements from the code I shared."
   Correct: the first pass took four and left these. */

/* An accented phrase in the headline. The reference sets `h1 em` in the
   accent colour at normal weight; ours takes Newsreader italic in
   --coral-deep, which is the only coral that may carry text. */
.kit-lede-h1 em { font-style: italic; font-weight: 400; color: var(--coral-deep); }

/* A lead paragraph that is bigger than body copy. */
.kit-lead { font-size: var(--fs-intro); line-height: 1.55; color: var(--ink); }

/* Numbered badges on the progression, not anonymous dots. Three stops
   that are a sequence should be numbered like one. */
.kit-rail li::before { display: none; }
.kit-rail-dot { position: absolute; top: -14px; left: 0; width: 28px; height: 28px;
  border-radius: 50%; background: var(--lavender-mark); color: #FFFFFF;
  display: grid; place-items: center; font-family: var(--font-body); font-size: 12px;
  font-weight: 600; font-variant-numeric: tabular-nums;
  box-shadow: 0 0 0 4px var(--kit-ladder-ring, var(--bg)); }
.kit-rail li { padding-top: 26px; }

/* The scope of the function as a hairline list in a card. This is the
   reference's list-card treatment, and it carries the seven areas
   Amber asked to keep represented — go-to-market, demand generation
   and sales enablement among them — which were otherwise absent. */
.kit-cover { background: var(--bg-raised); border: 1px solid var(--line); border-radius: 16px;
  padding: clamp(20px, 2.2vw, 28px); }
.kit-cover h3 { margin: 0 0 4px; }
.kit-cover ul { list-style: none; margin: 10px 0 0; padding: 0;
  columns: 2; column-gap: clamp(20px, 2.6vw, 38px); }
.kit-cover li { border-top: 1px solid var(--line); padding: 10px 0;
  font-size: var(--fs-body); color: var(--body); break-inside: avoid; }

/* A bold lead-in line above the body of a card. */
.kit-wc-lead { display: block; font-size: var(--fs-body); font-weight: 600; color: var(--ink);
  line-height: 1.45; margin: 0 0 10px; }

/* The comparison on its own tinted band, so the page has another
   change of surface before the end rather than running cream to the
   footer. */
.kit-band-blush { background: rgba(251, 213, 228, 0.34); border-color: rgba(217, 139, 168, 0.26); }

/* The reflection as a band rather than a small floating card. The
   quote was the weakest object on the page at 640px wide in the middle
   of nothing. */
.kit-reflect-band { background: var(--ink); border-radius: var(--radius);
  padding: clamp(40px, 5vw, 72px) clamp(26px, 3.4vw, 56px); text-align: center; }
.kit-reflect-band .kit-eyebrow { color: rgba(251, 213, 228, 0.9); }
.kit-reflect-band blockquote { margin: 16px auto 0; max-width: 920px; }
.kit-reflect-band p { font-family: var(--font-display); font-weight: 400;
  font-size: clamp(1.625rem, 1.2rem + 1.9vw, 2.5rem); line-height: 1.22; letter-spacing: -0.015em;
  color: var(--on-ink); margin: 0; text-wrap: balance; }

@media (max-width: 620px) {
  .kit-cover ul { columns: 1; }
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



# ===================================================================== E2
# Ported back from Framer, 2026-12-11. Amber: "port it back to the
# generator". Everything below was decided in the Framer tree and is
# written here because CLAUDE.md is explicit that the generators are the
# source of truth and the HTML is output.
#
# What the Framer round changed, in the order the problems were found:
#   1. The aura was missing entirely -- the page rendered on flat cream.
#   2. A coral italic clause in the H1 was a device off the reference
#      stylesheet, not ours. Five live pages use a pastel highlighter
#      tab instead, so this uses the live .tab-em .tab-blush classes.
#   3. The five workstream numbers ran 02, 05, 01, 03, 04 down the page.
#   4. One grid with `fit` rows let every card hug its own content, so
#      no row lined up. Two grids, one per row, fixes it.
#   5. Full-strength --lavender and --sage as card fills already mean
#      "Workflow and AI" and "Fractional leadership" on the live site,
#      and a third colour-coding set is capped out. All five cards are
#      white.
#   6. 26 rounded panels, 11 nested. DIGITAL-SYSTEM.md 8: "If content
#      does not need containing, do not contain it."
#   7. Every narrative section had a 5fr/7fr split header. The live
#      template is a reading column: 32 text elements, 3 left edges.
#      That split is a services-page device and it was the actual
#      reason the page read wrong as a case study.

E2_CSS = '''
/* ---- reading column: headings sit above their own prose ---- */
.e2-sec { padding: clamp(44px, 5.2vw, 84px) 0 0; }
.e2-col { display: flex; flex-direction: column; gap: 20px; align-items: flex-start; }
.e2-col > * { width: 100%; }
.e2-h { font-family: var(--font-display); font-weight: 400; font-size: var(--fs-h2);
  line-height: 1.18; letter-spacing: -0.01em; color: var(--ink); margin: 10px 0 0;
  max-width: 20ch; text-wrap: balance; }
.e2-h em { font-style: italic; }
.e2-body { max-width: 68ch; }
.e2-body > p { font-size: var(--fs-body); line-height: 1.68; color: var(--body); margin: 0; }
.e2-body > p + p { margin-top: 16px; }
.e2-body strong { color: var(--ink); font-weight: 600; }

/* ---- figures: a hairline, not a panel ---- */
.e2-res-head { display: flex; justify-content: space-between; gap: 20px;
  padding-bottom: 18px; border-bottom: 1px solid var(--line); }
.e2-res { display: grid; grid-template-columns: repeat(3, 1fr); padding-top: 24px; }
.e2-res > div { padding: 0 clamp(14px, 1.6vw, 26px); border-left: 1px solid var(--line);
  display: flex; flex-direction: column; gap: 8px; }
.e2-res > div:first-child { border-left: 0; padding-left: 0; }
.e2-res-n { font-family: var(--font-display); font-weight: 500;
  font-variant-numeric: tabular-nums; font-size: clamp(2rem, 1.5rem + 1.8vw, 2.9rem);
  line-height: 1; letter-spacing: -0.03em; color: var(--ink); }
.e2-res-w { font-size: var(--fs-small); font-weight: 600; line-height: 1.4; color: var(--ink); }
.e2-res-t { font-size: var(--fs-small); line-height: 1.5; color: var(--muted); }
.e2-res-note { font-size: var(--fs-small); line-height: 1.6; color: var(--muted);
  margin: 22px 0 0; max-width: 72ch; }

/* ---- the scope of the function: a hairline list, no card ---- */
.e2-cover { list-style: none; margin: 4px 0 0; padding: 0; max-width: 420px; }
.e2-cover li { border-top: 1px solid var(--line); padding: 11px 0;
  font-size: var(--fs-body); color: var(--body); }

/* ---- the five areas: two rows, five white cards ---- */
.e2-rows { display: grid; gap: clamp(16px, 1.8vw, 20px);
  margin-top: clamp(28px, 3.2vw, 42px); }
.e2-row-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: clamp(16px, 1.8vw, 20px);
  align-items: stretch; }
.e2-row-2 { display: grid; grid-template-columns: repeat(2, 1fr); gap: clamp(16px, 1.8vw, 20px);
  align-items: stretch; }
.e2-card { background: var(--bg-raised); border: 1px solid var(--line); border-radius: 16px;
  padding: clamp(22px, 2.2vw, 30px); display: flex; flex-direction: column; min-width: 0; }
.e2-card-top { display: flex; align-items: center; justify-content: space-between; gap: 14px;
  margin-bottom: 16px; }
.e2-n { font-family: var(--font-body); font-size: var(--fs-small); font-weight: 700;
  font-variant-numeric: tabular-nums; letter-spacing: 0.1em; color: var(--coral-deep); }
.e2-tag { font-family: var(--font-body); font-size: var(--fs-small); font-weight: 600;
  letter-spacing: 0.1em; text-transform: uppercase; color: var(--muted); }
.e2-card p.e2-join { font-size: var(--fs-small); font-style: italic; line-height: 1.5;
  color: var(--muted); margin: 0 0 14px; }
.e2-card h3 { font-family: var(--font-display); font-weight: 500; font-size: var(--fs-h4);
  line-height: 1.2; color: var(--ink); margin: 0 0 12px; }
.e2-card p { font-size: var(--fs-body); line-height: 1.62; color: var(--body); margin: 0; }
.e2-card p + p { margin-top: 12px; }
.e2-card strong { color: var(--ink); font-weight: 600; }
.e2-lead-in { display: block; font-size: var(--fs-body); font-weight: 600; color: var(--ink);
  line-height: 1.45; margin: 0 0 10px; }
.e2-link { display: inline-block; margin-top: 16px; font-size: var(--fs-small);
  font-weight: 600; color: var(--coral-deep); text-decoration: underline;
  text-decoration-color: rgba(184, 53, 74, 0.34); text-underline-offset: 4px; }
.e2-link:hover { text-decoration-color: var(--coral-deep); }

/* ---- figures beside the commercial narrative: rows, no card ---- */
.e2-pair { margin-top: 20px; }
.e2-pair > div { display: grid; grid-template-columns: minmax(0, auto) 1fr; gap: 16px;
  align-items: baseline; padding: 14px 0; }
.e2-pair > div + div { border-top: 1px solid var(--line); }
.e2-pair-n { font-family: var(--font-display); font-weight: 500;
  font-variant-numeric: tabular-nums; font-size: clamp(1.6rem, 1.3rem + 1.1vw, 2.1rem);
  line-height: 1; letter-spacing: -0.02em; color: var(--ink); }
.e2-pair-w { font-size: var(--fs-small); line-height: 1.5; color: var(--body); }
.e2-pair-w span { display: block; color: var(--muted); margin-top: 3px; }

/* ---- what the function can carry now ---- */
.e2-caps { list-style: none; margin: clamp(26px, 3vw, 40px) 0 0; padding: 0; max-width: 760px; }
.e2-caps li { border-top: 1px solid var(--line); padding: 16px 0;
  font-size: var(--fs-body); line-height: 1.5; color: var(--ink); }

/* ---- the reflection: the quote, not a slab ---- */
.e2-reflect { text-align: center; margin: clamp(40px, 5vw, 72px) auto 0; max-width: 920px; }
.e2-reflect p.e2-reflect-q { font-family: var(--font-display); font-weight: 400;
  font-size: clamp(1.625rem, 1.2rem + 1.9vw, 2.5rem); line-height: 1.22;
  letter-spacing: -0.015em; color: var(--ink); margin: 14px 0 0; text-wrap: balance; }

/* ---- the hero's engagement column ---- */
.kit-sum dl { margin: 0; }
.kit-sum dl > div { margin-top: 16px; }
.kit-sum .kit-eyebrow { margin-top: 24px; padding-top: 22px;
  border-top: 1px solid var(--line); }

@media (max-width: 1000px) { .e2-row-3 { grid-template-columns: 1fr 1fr; } }
@media (max-width: 860px) {
  .e2-res { grid-template-columns: 1fr; gap: 26px; }
  .e2-res > div { border-left: 0; padding: 0; }
  .e2-row-2 { grid-template-columns: 1fr; }
}
@media (max-width: 620px) { .e2-row-3 { grid-template-columns: 1fr; } }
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


# ---------------------------------------------- the second reference
# Amber: "i think there are better elements in here." These four are
# the ones that beat what I had.

def results_panel():
    """All four figures in one panel, with the caveat bound to them."""
    allfour = [LEDE_FIG] + [(n, w, when) for n, w, when, _ in FIGS]
    cells = '\n'.join('''          <div>
            <span class="kit-res-n">%s</span>
            <span class="kit-res-w">%s</span>
            <span class="kit-res-when">%s</span>
          </div>''' % (n, w, when) for n, w, when in allfour)
    return '''      <div class="kit-res">
        <div class="kit-res-head">
          <span class="kit-eyebrow">Selected outcomes</span>
          <span class="kit-eyebrow">Dec 2023 &#8211; present</span>
        </div>
        <div class="kit-res-grid">
%s
        </div>
        <p class="kit-res-note">%s</p>
      </div>''' % (cells, RESULTS_NOTE)


def summary_rule():
    """Engagement meta on a rule rather than inside a card."""
    rows = '\n'.join('          <div><dt>%s</dt><dd>%s</dd></div>' % (k, v) for k, v in LEDE_META)
    return '''        <dl class="kit-sum">
          <span class="kit-eyebrow">The engagement</span>
%s
        </dl>''' % rows


def rail():
    """The progression across the page rather than down it, numbered."""
    items = '\n'.join('''          <li>
            <span class="kit-rail-dot" aria-hidden="true">%d</span>
            <span class="kit-rail-when">%s</span>
            <span class="kit-rail-role">%s</span>
            <span class="kit-rail-what">%s</span>
          </li>''' % (i + 1, when, role, what)
                      for i, (when, role, what) in enumerate(LADDER))
    return '        <ul class="kit-rail">\n%s\n        </ul>' % items


def cover_card():
    """The scope of the function as a hairline list.

    concepts.FUNCTION_AREAS exists because Amber asked that demand
    generation, go-to-market and sales enablement stay represented. It
    was not on this page in either concept; the reference's list-card
    is where it belongs.
    """
    items = '\n'.join('            <li>%s</li>' % a for a in concepts.FUNCTION_AREAS)
    return '''        <div class="kit-cover">
          <h3 class="kit-eyebrow">What the function covers</h3>
          <ul>
%s
          </ul>
        </div>''' % items


def reflection():
    """The closing reflection as a band, not a small floating card."""
    return '''      <figure class="kit-reflect-band">
        <p class="kit-eyebrow">The reflection</p>
        <blockquote><p>%s</p></blockquote>
      </figure>''' % CLOSE


def compare_panel():
    """One panel, labelled columns, rows that cannot drift."""
    rows = '\n'.join('''        <div class="kit-cmp-row">
          <span>%s</span>
          <span><i aria-hidden="true">&rarr;</i>%s</span>
        </div>''' % (a, b) for a, b in BA)
    return '''      <div class="kit-cmp">
        <div class="kit-cmp-head">
          <span>The starting point</span>
          <span>The capability established</span>
        </div>
%s
      </div>''' % rows


# Two wide, three narrow. The spans go to the areas that carry
# evidence, so the grid says the same thing the tint does.
GRID_AREAS = [
    dict(n='02', tag='Built, not commissioned', wide=True, tint='lav',
         h='Marketing intelligence and application development', body=APP_BODY,
         link=('/projects/business-intelligence', 'Read the case study on the application'),
         art=True),
    dict(n='05', tag='Commercial outcome', wide=True, tint='sage',
         h='Commercial strategy and execution', body=COMM_BODY,
         link=('/projects/demand-generation-to-revenue',
               'Read the case study on connecting demand generation to revenue'),
         # The two figures as a pair rather than crammed into one line.
         # They are also what fills this card: its neighbour carries the
         # application still, so without them the sage block opened a
         # hole between the copy and the link.
         pair=True),
    dict(n='01', tag='', wide=False, tint='', h=PILLARS[0][1], body=[PILLARS[0][2], PILLARS[0][3]]),
    dict(n='03', tag='', wide=False, tint='', h=PILLARS[1][1], body=[PILLARS[1][2], PILLARS[1][3]]),
    dict(n='04', tag='', wide=False, tint='', h=PILLARS[2][1], body=[PILLARS[2][2], PILLARS[2][3]]),
]


def work_grid():
    cards = []
    for a in GRID_AREAS:
        cls = 'kit-wc'
        if a['wide']:
            cls += ' kit-wc-wide'
        if a['tint']:
            cls += ' kit-wc-' + a['tint']
        tag = ('<span class="kit-wc-tag">%s</span>' % a['tag']) if a['tag'] else ''
        # The reference lifts the opening claim out as its own bold
        # line above the body. Where our copy already opens with a
        # <strong>, that sentence is promoted rather than rewritten.
        body = list(a['body'])
        lead = ''
        m = re.match(r'^<strong>(.+?)</strong>\s*(.*)$', body[0], re.S)
        if m:
            lead = '            <span class="kit-wc-lead">%s</span>\n' % m.group(1)
            body[0] = m.group(2)
            if not body[0].strip():
                body.pop(0)
        inner = lead + paras(body, indent=12)
        extra = ''
        if a.get('art'):
            extra += '\n' + app_preview()
        if a.get('pair'):
            rows = '\n'.join('''            <div>
              <span class="kit-pair-n">%s</span>
              <span class="kit-pair-w">%s%s</span>
            </div>''' % (n, w, '<span>%s</span>' % when if when else '')
                             for n, w, when in COMM_FIGS)
            extra += '\n          <div class="kit-pair kit-pair-in">\n%s\n          </div>' % rows
        if a.get('link'):
            extra += '\n          <a class="kit-wc-link" href="%s">%s</a>' % a['link']
        out = ''
        if a.get('out'):
            when, n, w = a['out']
            out = ('\n          <p class="kit-wc-out"><span>%s</span><b>%s</b>%s</p>'
                   % (when, n, w))
        cards.append('''        <article class="%s" id="area-%s">
          <div class="kit-wc-top"><span class="kit-wc-n">%s</span>%s</div>
          <h3>%s</h3>
          <div class="kit-wc-main">
%s
          </div>%s%s
        </article>''' % (cls, a['n'], a['n'], tag, a['h'], inner, extra, out))
    return '      <div class="kit-grid">\n%s\n      </div>' % '\n'.join(cards)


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
        title=title, css=CSS + E2_CSS, body=body, nav=concepts.aura() + '\n' + nav, foot=foot,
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
        n='11', name='Results panel', cls='kit-res',
        prod='cst-res', stitch='Second reference — better than mine',
        why='All four figures in one container, divided by hairlines, with the caveat about the '
            'whole team <strong>inside</strong> the panel rather than floating under it. The four '
            'read as one object, and the qualification travels with the numbers it qualifies.',
        mods='Warm card on a hairline rather than the reference’s white-on-white, figures in '
             'Newsreader, labels on <code>--ink</code> and <code>--muted</code>. Two columns at '
             '1000px, one at 620px. <strong>The trade:</strong> this replaces the pastel cards, '
             'so if the pastels go back in they go on the panel, not on four separate tiles.',
        body=lambda: results_panel()),
    dict(
        n='12', name='Progression rail', cls='kit-rail',
        prod='cst-rail', stitch='Second reference — better than mine',
        why='The same three titles, across the page instead of down it. Three stops is exactly '
            'the number that reads better left to right, and the vertical version left half the '
            'width empty beside it.',
        mods='Dots sit on the rule in <code>--lavender-mark</code>, ringed in the panel colour. '
             'Flips back to a vertical left rail below 860px, where across-the-page stops '
             'working.',
        body=lambda: '      <div class="kit-band kit-band-lav" '
                     'style="--kit-ladder-ring: #F1EEFB">\n' + rail() + '\n      </div>'),
    dict(
        n='13', name='Comparison panel', cls='kit-cmp',
        prod='cst-cmp', stitch='Second reference — best of three attempts',
        why='One panel, both columns labelled once at the top, and each pair on a row that spans '
            'the full width. A pair cannot drift because a pair is a row.',
        mods='<strong>This beats both earlier versions.</strong> My merged grid guaranteed '
             'alignment but lost the column labels; the Stitch two-card version kept the labels '
             'and the tint but needed five forced equal rows to hold alignment. This needs '
             'neither. On mobile the columns stack and the old state takes a strikethrough, so '
             'the direction of travel survives the collapse.',
        body=lambda: compare_panel()),
    dict(
        n='14', name='Workstream grid', cls='kit-grid / kit-wc',
        prod='cst-areas (alternative)', stitch='Second reference — adapted',
        why='Five areas on a six-column grid: two spanning three, three spanning two. Varied '
            'without being five identical rows, and it fits in two rows where my cards-plus-'
            'panels took three stacked blocks.',
        mods='<strong>The spans are reassigned.</strong> The reference gives the width to 01 and '
             '02, by position. Here it goes to 02 and 05 — the two areas that carry evidence '
             '— so the grid says the same thing the tint says, and a visitor can tell which '
             'claims have proof behind them without reading. The reference tints three of five '
             'with no rule behind which three; that would be decoration, and it would spend the '
             'colour cap for nothing.',
        body=lambda: work_grid()),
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


def concept_e():
    """The second reference's system: meta on a rule, all four figures
    in one panel, the progression across the page, the five areas on an
    asymmetric grid, and the comparison as one labelled panel."""
    body = '''    <section class="kit-wrap">
      <div class="kit-lede">
        <div>
          <a class="cst-back" href="/projects">All case studies</a>
          <p class="kit-eyebrow kit-eyebrow-coral">%s</p>
          <h1 class="kit-lede-h1">%s</h1>
          <p class="kit-lede-deck">%s</p>
        </div>
%s
      </div>
    </section>

    <section class="kit-wrap" style="padding-bottom: clamp(8px, 1vw, 16px)">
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
          <div class="kit-split-body">
%s
          </div>
        </div>
%s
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
    </section>

    <section class="kit-wrap kit-sec" id="changed">
      <div class="kit-band kit-band-blush">
%s
        <div style="margin-top: clamp(26px, 3vw, 40px)">
%s
        </div>
      </div>
    </section>

    <section class="kit-wrap kit-sec">
%s
    </section>

%s
%s
''' % (EYEBROW, H1_EM, DECK, summary_rule(),
       results_panel(),
       nav_bar(),
       split('The context', INSIGHT, INSIGHT_BODY),
       cover_card(), paras(ROLE_BODY, indent=12), rail(),
       jump_nav(), work_grid(),
       split('What changed', 'The starting point, and the capabilities established',
             [CHANGED_LEAD]),
       compare_panel(),
       reflection(),
       concepts.shell_related(), concepts.CTA_BLOCK)
    render('concept-e', 'Concept E &#8212; the flagship, second reference',
           'Concept E',
           'The four elements Amber picked out of the second reference, rebuilt on our tokens. '
           'Compare against <a href="/mockups/concept-d.html">Concept D</a>. Same words and same '
           'figures as <a href="/projects/marketing-function-next-stage">the real case '
           'study</a>.',
           body)




# ===================================================== E2, the ported page

# The five areas in render order, renumbered so the sequence counts.
# Numbers are ordinals of presentation, not names of areas: they follow
# the layout, which is why they are literals here rather than carried on
# the content.
E2_AREAS = [
    dict(n='01', h=PILLARS[0][1], join='',
         lead='Start from the business plan, not the marketing plan.',
         body=['The first question was where the company intended to be, and what it would need '
               'from marketing to get there. I direct the annual marketing budget: resource '
               'allocation, forecasting and scenario-based financial planning, argued in the same '
               'language as every other commercial case.']),
    dict(n='02', h=PILLARS[1][1],
         join='The plan named what the function had to deliver. The next question was who would '
              'deliver it.',
         lead='', body=[PILLARS[1][2], PILLARS[1][3]]),
    dict(n='03', h=PILLARS[2][1],
         join='Roles settle who does the work. The operating model settles how it moves.',
         lead='', body=[PILLARS[2][2], PILLARS[2][3]]),
    dict(n='04', h='Marketing intelligence and application development', tag='Built, not commissioned',
         join='A function that can hand work on still needs one account of how that work performed.',
         lead='', body=APP_BODY, art=True,
         link=('/projects/business-intelligence', 'Read the case study on the application')),
    dict(n='05', h='Commercial strategy and execution', tag='Commercial outcome',
         join='That reading is what the commercial argument runs on.',
         lead='', body=COMM_BODY, pair=True,
         link=('/projects/demand-generation-to-revenue',
               'Read the case study on connecting demand generation to revenue')),
]

# DRAFT 1, approved 2026-12-11: the two "before" items that had nowhere to
# live once the comparison stopped being a comparison.
E2_CONTEXT = [
    INSIGHT_BODY[0],
    'The marketing plan gets written first, and each investment gets argued on its own.',
    INSIGHT_BODY[1],
]


def e2_card(a):
    bits = ['      <article class="e2-card" id="area-%s">' % a['n']]
    tag = '<span class="e2-tag">%s</span>' % a.get('tag', '') if a.get('tag') else ''
    bits.append('        <div class="e2-card-top"><span class="e2-n">%s</span>%s</div>' % (a['n'], tag))
    if a['join']:
        bits.append('        <p class="e2-join">%s</p>' % a['join'])
    bits.append('        <h3>%s</h3>' % a['h'])
    if a['lead']:
        bits.append('        <p><span class="e2-lead-in">%s</span></p>' % a['lead'])
    for p in a['body']:
        bits.append('        <p>%s</p>' % p)
    if a.get('art'):
        bits.append(app_preview())
    if a.get('pair'):
        rows = '\n'.join('''          <div>
            <span class="e2-pair-n">%s</span>
            <span class="e2-pair-w">%s%s</span>
          </div>''' % (n, w, '<span>%s</span>' % when if when else '')
                         for n, w, when in COMM_FIGS)
        bits.append('        <div class="e2-pair">\n%s\n        </div>' % rows)
    if a.get('link'):
        bits.append('        <a class="e2-link" href="%s">%s</a>' % a['link'])
    bits.append('      </article>')
    return '\n'.join(bits)


def concept_e2():
    figs = '\n'.join('''        <div>
          <span class="e2-res-n">%s</span>
          <span class="e2-res-w">%s</span>
          <span class="e2-res-t">%s</span>
        </div>''' % (n, w, when) for n, w, when, _ in FIGS)
    cover = '\n'.join('        <li>%s</li>' % a for a in concepts.FUNCTION_AREAS)
    caps = '\n'.join('        <li>%s</li>' % b for _, b in BA)
    ctx = '\n'.join('        <p>%s</p>' % p for p in E2_CONTEXT)
    role = '\n'.join('        <p>%s</p>' % p for p in ROLE_BODY)
    row3 = '\n'.join(e2_card(a) for a in E2_AREAS[:3])
    row2 = '\n'.join(e2_card(a) for a in E2_AREAS[3:])

    body = '''    <section class="kit-wrap">
      <div class="kit-lede">
        <div>
          <a class="cst-back" href="/projects">All case studies</a>
          <p class="kit-eyebrow kit-eyebrow-coral">%s</p>
          <h1 class="kit-lede-h1">Building a marketing function for
            <span class="tab-em tab-blush">its next stage of growth</span></h1>
          <p class="kit-lede-deck">%s</p>
        </div>
        <div class="kit-sum">
          <p class="e2-res-n" style="font-size: clamp(3rem, 2.2rem + 3vw, 4.75rem)">421%%</p>
          <p class="e2-res-w" style="font-size: var(--fs-body); margin-top: 10px">year-over-year
            growth in marketing-sourced new customer bookings</p>
          <p class="e2-res-t" style="margin-top: 8px">through October 15, 2026, against the
            equivalent 2025 period</p>
          <p class="kit-eyebrow">The engagement</p>
          <dl>
%s
          </dl>
        </div>
      </div>
    </section>

    <section class="kit-wrap">
      <div class="e2-res-head">
        <span class="kit-eyebrow">Selected outcomes</span>
        <span class="kit-eyebrow">Dec 2023 &#8211; present</span>
      </div>
      <div class="e2-res">
%s
      </div>
      <p class="e2-res-note">%s</p>
    </section>

%s

    <section class="kit-wrap e2-sec" id="context">
      <div class="e2-col">
        <div>
          <p class="kit-eyebrow">The context</p>
          <h2 class="e2-h">%s</h2>
        </div>
        <div class="e2-body">
%s
        </div>
      </div>
    </section>

    <section class="kit-wrap e2-sec" id="role">
      <div class="e2-col">
        <div>
          <p class="kit-eyebrow">Leadership</p>
          <h2 class="e2-h">Evolving the marketing function</h2>
        </div>
        <div>
          <p class="kit-eyebrow">What the function covers</p>
          <ul class="e2-cover">
%s
          </ul>
        </div>
        <div class="e2-body">
%s
        </div>
      </div>
%s
    </section>

    <section class="kit-wrap e2-sec" id="built">
      <p class="kit-eyebrow">What I built</p>
      <h2 class="e2-h">Building the function</h2>
      <div class="e2-rows">
        <div class="e2-row-3">
%s
        </div>
        <div class="e2-row-2">
%s
        </div>
      </div>
    </section>

    <section class="kit-wrap e2-sec" id="changed">
      <div class="e2-col">
        <div>
          <p class="kit-eyebrow">What changed</p>
          <h2 class="e2-h">What the function can carry now</h2>
        </div>
        <div class="e2-body">
          <p>%s</p>
        </div>
      </div>
      <ul class="e2-caps">
%s
      </ul>
    </section>

    <section class="kit-wrap e2-sec">
      <figure class="e2-reflect">
        <p class="kit-eyebrow">The reflection</p>
        <blockquote><p class="e2-reflect-q">&#8220;%s&#8221;</p></blockquote>
      </figure>
    </section>

%s
%s
''' % (EYEBROW, DECK, '\n'.join('              <div><dt>%s</dt><dd>%s</dd></div>' % (k, v)
                                for k, v in LEDE_META),
       figs, RESULTS_NOTE, nav_bar(), INSIGHT, ctx, cover, role, rail(),
       row3, row2, CHANGED_LEAD, caps, CLOSE,
       concepts.shell_related(), concepts.CTA_BLOCK)

    render('concept-e2', 'Concept E2 &#8212; ported from Framer', 'Concept E2',
           'The Framer build, written back into the generator. Same words and same figures as '
           '<a href="/projects/marketing-function-next-stage">the real case study</a>.',
           body)


def main():
    render('components', 'Case study component kit &#8212; adapted from both references',
           'Component kit',
           'Fourteen components adapted from Amber&#8217;s two design references onto the real '
           'design system. Nothing here is live.',
           spec_sheet())
    concept_d()
    concept_e()
    concept_e2()


if __name__ == '__main__':
    main()
