"""Three creative directions for the flagship case study.

Amber's brief, 2026-12-10: "Before redesigning every case study, create
three distinctly different visual concepts using the flagship marketing
leadership case study. Direction A: Premium editorial portfolio.
Direction B: Boutique strategy consulting. Direction C: Contemporary
executive personal brand. Create actual rendered prototypes, not just
written descriptions. Do not prematurely combine the three concepts."

THE CONTENT IS DEFINED ONCE, BELOW, AND ALL THREE RENDER FROM IT. That
is deliberate: the brief also says "do not rewrite the case study
content as part of the visual audit", so the only variable between the
three files is composition. Every word is the live page's, and no
figure is invented.

Output goes to mockups/, which _redirects forces to 404 and robots.txt
disallows, so none of this is reachable on the live site. Nothing is
deployed until Amber picks a direction.

Run from tools/gen/.
"""
import os
import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shell

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'mockups')

# ---------------------------------------------------------------- content

EYEBROW = 'Marketing leadership &amp; growth'
H1 = 'Building a marketing function for its next stage of growth'
DECK = ('A marketing team can be good at its work and still be built for the size the business '
        'used to be. This is the part underneath the campaigns: the roles, the operating model, '
        'the way performance is read, and the investment behind all of it.')

META = [('Context', 'Senior in-house marketing leadership'),
        ('Role', 'Owner of the marketing function'),
        ('Progression', 'Promoted twice in just over two years, to ownership of the whole function'),
        ('Focus', 'Organizational design, operating model, marketing intelligence, investment planning')]

# The progression, from Amber's resume. Titles only, no employer: this is
# the anonymous page and it carries the approved figures.
LADDER = [('Dec 2023', 'Director of Demand Generation', 'Acquisition strategy, pipeline generation and marketing performance.'),
          ('2025', 'Director of Growth Marketing &amp; Enablement', 'The brief widens from demand generation to the function around it.'),
          ('2026', 'Vice President, Growth Marketing &amp; Enablement', 'Ownership of the whole function, and a seat on the Executive Leadership Team.')]

RESULTS = [('421%', 'year-over-year growth in marketing-sourced new customer bookings',
            'through October 15, 2026, against the equivalent 2025 period'),
           ('2.6x', 'median marketing-sourced new customer booking value', '2025 to 2026'),
           ('119%', 'more organic MQLs', '2025'),
           ('30%', 'forecast year-over-year reduction in professional services spending', '2026 forecast')]
RESULTS_NOTE = ('Selected marketing performance and investment outcomes. The results came from the '
                'whole team and the wider business working toward the same targets.')

INSIGHT = ('A growing business outgrows the shape its marketing was built for, and it usually '
           'happens while the campaigns are <em>still working.</em>')
INSIGHT_BODY = [
    'What lags is the structure underneath: roles drawn for an earlier size of company, operating '
    'knowledge living in individual heads, and a record of what has been spent and what it returned '
    'sitting in several places at once.',
    'None of that is a failure. It is what happens when a function keeps delivering while the business '
    'around it changes shape. <strong>The question is never how to fix marketing.</strong> It is what '
    'marketing needs to become so the next stage of growth does not have to wait for it.']

ROLE_BODY = [
    'I joined in December 2023 as Director of Demand Generation, initially focused on acquisition '
    'strategy, pipeline generation and marketing performance.',
    'As the organization evolved, my responsibilities expanded to encompass the broader marketing '
    'function. This required reevaluating how the team was structured, how resources were allocated, '
    'how performance was measured and how marketing supported the company&#8217;s commercial objectives.',
    '<strong>The challenge was not simply to produce more marketing. It was to build a function capable '
    'of supporting the business through changing priorities and resource constraints.</strong>',
    'That meant balancing immediate revenue needs with longer-term investments in people, processes, '
    'technology and marketing infrastructure.']

WORK = [('Marketing strategy and business alignment',
         '<strong>Start from the business plan, not the marketing plan.</strong> The first question was '
         'where the company intended to be, and what it would need from marketing to get there. The '
         'marketing plan came second, and it was shorter for it.'),
        ('Organizational design and team development',
         'I drew the roles the function would need at the next stage, then worked out which of them '
         'existed, which could be grown into, and which had to be brought in. It is tempting to hire for '
         'the work in front of you instead.'),
        ('The operating model',
         'How the work actually moves: who decides, what gets written down, and what the team can hand on '
         'without a meeting. A function that only runs when a particular person is in the room has a '
         'ceiling.'),
        ('Marketing intelligence',
         'One place to read performance, with the age of every figure visible, so a quarter can be set '
         'against the same quarter two years back.'),
        ('Investment planning',
         'The budget argued in the same language as every other commercial case. That matters more than '
         'it sounds: marketing budgets get cut when nobody outside marketing can explain them.')]

BA = [('Roles drawn for an earlier size of company', 'Roles drawn for the stage the business is heading into'),
      ('Operating knowledge living in individual heads', 'One operating model the team helped shape and can hand on'),
      ('A record of spend and return sitting in several places', 'Performance in one place, with the age of every figure visible'),
      ('A marketing plan written first', 'A marketing plan written from the business plan, and shorter for it'),
      ('Investment argued case by case', 'An investment case in the same language as every other commercial one')]

EXTRA = ('Two things sit behind those figures and are worth separating out. <strong>Marketing programs '
         'sourced 80% of new customers in 2026 to date</strong>, which is the number that decides whether '
         'a marketing function is a cost centre or a commercial one. And in paid search, <strong>conversions '
         'rose 80% while cost per conversion came down 50%</strong>, which is the same budget doing roughly '
         'four times the work.')

CLOSE = ('I used to measure a year by what marketing produced. I measure it now by what the function '
         'can carry without me in the room.')

NOTE = ('A concept, not a live page. Same words and same figures as '
        '<a href="/projects/marketing-function-next-stage">the real case study</a>; only the composition differs.')


# ---------------------------------------------------------------- shell

PAGE = '''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="robots" content="noindex, nofollow">
<title>{title}</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Fraunces:ital,opsz,wght@0,9..144,400;0,9..144,500;0,9..144,600;1,9..144,400;1,9..144,500&family=Manrope:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/styles.css">
<style>
.cx-flag {{ background: var(--ink); color: var(--bg); margin: 0;
  font-family: var(--font-body); font-size: 13px; line-height: 1.5; padding: 10px 20px; text-align: center; }}
.cx-flag a {{ color: var(--butter, #FCE4C4); }}
.cx-flag strong {{ letter-spacing: 0.08em; text-transform: uppercase; margin-right: 8px; }}
main {{ padding-bottom: 60px; }}
/* styles.css carries a global `section {{ padding: 104px 0 }}`. Each
   concept owns its own vertical rhythm, so it is reset here rather than
   fought with in three places. */
main section {{ padding: 0; }}
{css}
</style>
</head>
<body class="{bodycls}">
<a class="skip-link" href="#main">Skip to content</a>
<p class="cx-flag"><strong>{label}</strong> {note}</p>
{nav}
<main id="main">
{body}
</main>
{foot}
<script src="/main.js" defer></script>
</body>
</html>
'''


def aura():
    """The site's pastel aura, lifted from projects.html like the nav.

    THIS WAS THE WHOLE PROBLEM. The first three concepts shipped without
    it, so they rendered on flat cream with the site's signature
    background missing, and I compensated by inventing a bespoke
    gradient hero, a coral decorative rule and pastel slabs. Amber:
    "it feels like this drifted a bit off brand". Every symptom traced
    back to one absent div. DIGITAL-SYSTEM.md §7 is explicit: the
    branded gradient "is site-wide and shared", which means a page
    takes it, it does not grow its own.
    """
    src = open(shell.SRC).read()
    i = src.index('  <div class="aura"')
    j = src.index('</div>', i) + len('</div>')
    return src[i:j]


def page(slug, title, label, css, body, bodycls=''):
    nav, foot = shell.blocks()
    html = PAGE.format(title=title, css=css, body=body, nav=aura() + '\n' + nav, foot=foot,
                       label=label, note=NOTE, bodycls=bodycls)
    path = os.path.join(OUT, slug + '.html')
    open(path, 'w').write(html)
    print('wrote %s  %d chars' % (path, len(html)))


def meta_dl(cls=''):
    rows = '\n'.join('      <div><dt>%s</dt><dd>%s</dd></div>' % (k, v) for k, v in META)
    return '    <dl class="%s">\n%s\n    </dl>' % (cls, rows)


# ============================================================ DIRECTION A
# Premium editorial portfolio. A long-read feature: one enormous opening
# statement, a narrow reading measure with figures breaking out wider,
# and numbers set as editorial furniture rather than as cards. The
# argument of this direction is that the writing is the strongest asset
# on the page, so the design should get out of its way and frame it.

A_CSS = '''
.ea-wrap { max-width: 1240px; margin: 0 auto; padding: 0 clamp(20px, 4vw, 60px); }
.ea-hero { padding: clamp(80px, 9vw, 150px) 0 clamp(44px, 5vw, 72px); }
.ea-eyebrow { font-family: var(--font-body); font-size: var(--fs-eyebrow); font-weight: 600;
  letter-spacing: 0.14em; text-transform: uppercase; color: var(--coral-deep); line-height: 1.5; }
.ea-h1 { font-family: var(--font-display); font-weight: 400; font-size: clamp(42px, 6.4vw, 88px);
  line-height: 1.02; letter-spacing: -0.03em; margin: clamp(18px, 2vw, 28px) 0 0; max-width: 16ch; }
.ea-deck { font-size: var(--fs-h4); line-height: 1.5; color: var(--body); max-width: 46ch;
  margin: clamp(24px, 3vw, 38px) 0 0; }
.ea-byline { display: flex; flex-wrap: wrap; gap: 4px 28px; margin: clamp(34px, 4vw, 52px) 0 0;
  padding-top: 20px; border-top: 1px solid var(--line); }
.ea-byline div { display: flex; gap: 8px; align-items: baseline; }
.ea-byline dt { font-family: var(--font-body); font-size: var(--fs-eyebrow); font-weight: 600;
  letter-spacing: 0.1em; text-transform: uppercase; color: var(--muted); line-height: 1.5; }
.ea-byline dd { margin: 0; font-size: var(--fs-small); color: var(--ink); line-height: 1.5; max-width: 34ch; }

/* By the numbers, as a magazine sets it: rules, not boxes. */
.ea-scores { border-top: 2px solid var(--ink); border-bottom: 1px solid var(--line);
  padding: clamp(26px, 3vw, 38px) 0; margin: clamp(44px, 5vw, 72px) 0 0; }
.ea-scores-h { font-family: var(--font-body); font-size: var(--fs-eyebrow); font-weight: 600;
  letter-spacing: 0.14em; text-transform: uppercase; color: var(--muted); line-height: 1.5;
  margin-bottom: clamp(20px, 2.4vw, 30px); }
.ea-scores ul { list-style: none; margin: 0; padding: 0; display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr)); gap: clamp(20px, 2.6vw, 40px); }
.ea-scores li + li { border-left: 1px solid var(--line); padding-left: clamp(20px, 2.6vw, 40px); }
.ea-n { display: block; font-family: var(--font-display); font-weight: 500;
  font-size: clamp(38px, 4.4vw, 62px); line-height: 0.95; letter-spacing: -0.035em; color: var(--ink); }
.ea-w { display: block; margin-top: 14px; font-size: var(--fs-body); line-height: 1.45; color: var(--ink); }
.ea-when { display: block; margin-top: 7px; font-size: var(--fs-eyebrow); line-height: 1.45; color: var(--muted); }
.ea-note { margin: clamp(20px, 2.4vw, 28px) 0 0; font-size: var(--fs-eyebrow); color: var(--muted);
  line-height: 1.5; max-width: 72ch; }

/* The reading column. Narrow on purpose: 62ch, not the 140 characters
   the live page runs at 1440. Figures break out of it. */
.ea-read { max-width: 62ch; margin: 0; }
.ea-sec { padding: clamp(54px, 6vw, 88px) 0 0; }
.ea-kicker { font-family: var(--font-body); font-size: var(--fs-eyebrow); font-weight: 600;
  letter-spacing: 0.14em; text-transform: uppercase; color: var(--muted); line-height: 1.5; }
.ea-h2 { font-family: var(--font-display); font-weight: 400; font-size: clamp(30px, 3.6vw, 48px);
  line-height: 1.1; letter-spacing: -0.02em; margin: 10px 0 clamp(20px, 2.2vw, 28px); max-width: 22ch; }
.ea-read p { font-size: var(--fs-body); line-height: 1.68; color: var(--body); }
.ea-read p + p { margin-top: 1.1em; }
.ea-read p strong { color: var(--ink); font-weight: 600; }

/* The opening statement, set as a spread rather than a heading. */
.ea-state { padding: clamp(60px, 7vw, 104px) 0 0; }
.ea-state p { font-family: var(--font-display); font-weight: 400; font-size: clamp(27px, 3.4vw, 46px);
  line-height: 1.18; letter-spacing: -0.02em; color: var(--ink); max-width: 20ch; margin: 0; }
.ea-state em { font-style: italic; color: var(--coral-deep); }

/* Workstreams as an editorial list: numeral in the margin, no cards. */
.ea-ws { list-style: none; margin: clamp(28px, 3vw, 40px) 0 0; padding: 0; counter-reset: ea; }
.ea-ws > li { counter-increment: ea; display: grid; grid-template-columns: 3.4rem minmax(0, 1fr);
  gap: 0 clamp(16px, 2vw, 28px); padding: clamp(24px, 2.6vw, 32px) 0; border-top: 1px solid var(--line); }
.ea-ws > li:last-child { border-bottom: 1px solid var(--line); }
.ea-ws > li::before { content: counter(ea, decimal-leading-zero); font-family: var(--font-display);
  font-size: var(--fs-h4); color: var(--coral-deep); line-height: 1.3; grid-row: 1 / span 2; }
.ea-ws h3 { grid-column: 2; font-family: var(--font-display); font-weight: 500; font-size: var(--fs-h3);
  line-height: 1.25; letter-spacing: -0.015em; margin: 0 0 8px; }
.ea-ws p { grid-column: 2; font-size: var(--fs-body); line-height: 1.6; color: var(--body); margin: 0;
  max-width: 58ch; }

/* The ladder, as a horizontal rule with three stops. */
.ea-ladder { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: clamp(18px, 2.4vw, 36px); margin: clamp(28px, 3vw, 40px) 0 0; }
.ea-ladder li { list-style: none; padding-top: 20px; border-top: 2px solid var(--lavender); }
.ea-ladder li:nth-child(2) { border-top-color: var(--peach); }
.ea-ladder li:nth-child(3) { border-top-color: var(--coral); }
.ea-when-s { font-family: var(--font-body); font-size: var(--fs-eyebrow); font-weight: 600;
  letter-spacing: 0.1em; text-transform: uppercase; color: var(--muted); line-height: 1.5; }
.ea-title { display: block; font-family: var(--font-display); font-size: var(--fs-h4); line-height: 1.25;
  color: var(--ink); margin: 8px 0 8px; }
.ea-ladder p { font-size: var(--fs-small); line-height: 1.55; color: var(--body); margin: 0; }

/* Before and after, as a two-column editorial table. */
.ea-ba { margin: clamp(28px, 3vw, 40px) 0 0; border-top: 2px solid var(--ink); }
.ea-ba-h { display: grid; grid-template-columns: 1fr 1fr; gap: clamp(20px, 3vw, 48px); padding: 14px 0; }
.ea-ba-h span { font-family: var(--font-body); font-size: var(--fs-eyebrow); font-weight: 600;
  letter-spacing: 0.12em; text-transform: uppercase; color: var(--muted); line-height: 1.5; }
.ea-ba-h span:last-child { color: var(--coral-deep); }
.ea-ba ul { list-style: none; margin: 0; padding: 0; }
.ea-ba li { display: grid; grid-template-columns: 1fr 1fr; gap: clamp(20px, 3vw, 48px);
  padding: clamp(16px, 1.8vw, 22px) 0; border-top: 1px solid var(--line); font-size: var(--fs-body);
  line-height: 1.5; }
.ea-ba li span:first-child { color: var(--muted); }
.ea-ba li span:last-child { color: var(--ink); }
.ea-ba li:last-child { border-bottom: 1px solid var(--line); }

.ea-pull { margin: clamp(60px, 7vw, 104px) 0 0; padding: clamp(34px, 4vw, 56px) 0;
  border-top: 1px solid var(--line); border-bottom: 1px solid var(--line); }
.ea-pull p { font-family: var(--font-display); font-weight: 400; font-style: italic;
  font-size: clamp(24px, 2.8vw, 38px); line-height: 1.25; letter-spacing: -0.015em; color: var(--ink);
  max-width: 24ch; margin: 0; }

@media (max-width: 900px) {
  .ea-scores ul { grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 28px; }
  .ea-scores li + li { border-left: 0; padding-left: 0; }
  .ea-scores li:nth-child(n+3) { border-top: 1px solid var(--line); padding-top: 24px; }
  .ea-ladder { grid-template-columns: 1fr; }
}
@media (max-width: 680px) {
  .ea-scores ul { grid-template-columns: 1fr; }
  .ea-scores li + li { border-top: 1px solid var(--line); padding-top: 24px; }
  .ea-ba-h, .ea-ba li { grid-template-columns: 1fr; gap: 6px; }
  .ea-ws > li { grid-template-columns: 2.4rem minmax(0, 1fr); }
}
'''


def direction_a():
    scores = '\n'.join(
        '        <li><span class="ea-n">%s</span><span class="ea-w">%s</span>'
        '<span class="ea-when">%s</span></li>' % r for r in RESULTS)
    byline = '\n'.join('      <div><dt>%s</dt><dd>%s</dd></div>' % (k, v) for k, v in META)
    ws = '\n'.join('        <li><h3>%s</h3><p>%s</p></li>' % (h, b) for h, b in WORK)
    ladder = '\n'.join('      <li><span class="ea-when-s">%s</span><span class="ea-title">%s</span>'
                       '<p>%s</p></li>' % r for r in LADDER)
    ba = '\n'.join('        <li><span>%s</span><span>%s</span></li>' % r for r in BA)
    role = '\n'.join('        <p>%s</p>' % p for p in ROLE_BODY)
    insight = '\n'.join('        <p>%s</p>' % p for p in INSIGHT_BODY)

    body = '''
  <article class="ea-wrap">

    <header class="ea-hero">
      <p class="ea-eyebrow">%(eyebrow)s</p>
      <h1 class="ea-h1">%(h1)s</h1>
      <p class="ea-deck">%(deck)s</p>
      <dl class="ea-byline">
%(byline)s
      </dl>
    </header>

    <section class="ea-scores" aria-labelledby="ea-sc">
      <p class="ea-scores-h" id="ea-sc">By the numbers</p>
      <ul>
%(scores)s
      </ul>
      <p class="ea-note">%(note)s</p>
    </section>

    <section class="ea-state">
      <p>%(insight)s</p>
    </section>

    <section class="ea-sec">
      <div class="ea-read">
%(insight_body)s
      </div>
    </section>

    <section class="ea-sec">
      <p class="ea-kicker">The role</p>
      <h2 class="ea-h2">Evolving the marketing function</h2>
      <div class="ea-read">
%(role)s
      </div>
      <ul class="ea-ladder">
%(ladder)s
      </ul>
    </section>

    <section class="ea-sec">
      <p class="ea-kicker">The work</p>
      <h2 class="ea-h2">Five workstreams, and what each one turned on</h2>
      <ol class="ea-ws">
%(ws)s
      </ol>
    </section>

    <section class="ea-sec">
      <p class="ea-kicker">What changed</p>
      <h2 class="ea-h2">The starting point, and the direction</h2>
      <div class="ea-read"><p>%(extra)s</p></div>
      <div class="ea-ba">
        <div class="ea-ba-h"><span>The starting point</span><span>The direction</span></div>
        <ul>
%(ba)s
        </ul>
      </div>
    </section>

    <section class="ea-pull">
      <p>&#8220;%(close)s&#8221;</p>
    </section>

  </article>
''' % dict(eyebrow=EYEBROW, h1=H1, deck=DECK, byline=byline, scores=scores, note=RESULTS_NOTE,
           insight=INSIGHT, insight_body=insight, role=role, ladder=ladder, ws=ws, ba=ba,
           extra=EXTRA, close=CLOSE)
    page('concept-a-editorial', 'Concept A: premium editorial portfolio',
         'Concept A &middot; Premium editorial', A_CSS, body)


# ============================================================ DIRECTION B
# Boutique strategy consulting. A document rather than a feature: a
# pinned contents rail, numbered sections, a summary panel at the top
# that answers the whole engagement before the reader commits, and data
# presented as data. The argument of this direction is that the audience
# with the most buying power reads fastest and skims first, so the page
# should be navigable and scannable before it is beautiful. Restrained
# on colour: pastels appear only as rules.

B_CSS = '''
.eb-shell { max-width: 1280px; margin: 0 auto; padding: 0 clamp(20px, 4vw, 56px); }
.eb-head { padding: clamp(60px, 6.5vw, 104px) 0 clamp(30px, 3.4vw, 44px); }
.eb-eyebrow { font-family: var(--font-body); font-size: var(--fs-eyebrow); font-weight: 600;
  letter-spacing: 0.14em; text-transform: uppercase; color: var(--muted); line-height: 1.5; }
.eb-h1 { font-family: var(--font-display); font-weight: 500; font-size: clamp(32px, 3.9vw, 54px);
  line-height: 1.1; letter-spacing: -0.02em; margin: 14px 0 0; max-width: 20ch; }
.eb-deck { font-size: var(--fs-h4); line-height: 1.5; color: var(--body); max-width: 54ch; margin: 18px 0 0; }

/* Engagement at a glance: the whole thing answered before the reader commits. */
.eb-glance { border: 1px solid var(--line); border-top: 3px solid var(--ink); border-radius: 4px;
  background: var(--bg-raised); padding: clamp(24px, 2.8vw, 36px); margin: clamp(30px, 3.4vw, 44px) 0 0; }
.eb-glance-h { margin: 0; font-family: var(--font-body); font-size: var(--fs-eyebrow); font-weight: 600;
  letter-spacing: 0.14em; text-transform: uppercase; color: var(--muted); line-height: 1.5;
  margin-bottom: 18px; }
.eb-glance dl { display: grid; grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
  gap: 18px clamp(22px, 2.6vw, 36px); margin: 0; }
.eb-glance dt { font-family: var(--font-body); font-size: var(--fs-eyebrow); font-weight: 600;
  letter-spacing: 0.1em; text-transform: uppercase; color: var(--muted); line-height: 1.5;
  padding-bottom: 6px; border-bottom: 1px solid var(--line); margin-bottom: 8px; }
.eb-glance dd { margin: 0; font-size: var(--fs-small); line-height: 1.55; color: var(--ink); }

/* Data as data: aligned grid, period labels in a fixed column. */
.eb-data { margin: clamp(26px, 3vw, 38px) 0 0; border: 1px solid var(--line); border-radius: 4px;
  overflow: hidden; background: var(--bg-raised); }
.eb-data-h { margin: 0; padding: 14px clamp(18px, 2vw, 26px); border-bottom: 1px solid var(--line);
  font-family: var(--font-body); font-size: var(--fs-eyebrow); font-weight: 600; letter-spacing: 0.12em;
  text-transform: uppercase; color: var(--muted); line-height: 1.5; background: rgba(46,42,39,0.02); }
.eb-data ul { list-style: none; margin: 0; padding: 0; }
.eb-data li { display: grid; grid-template-columns: 7.5rem minmax(0, 1fr) 15rem; gap: clamp(14px, 2vw, 28px);
  align-items: baseline; padding: clamp(14px, 1.6vw, 20px) clamp(18px, 2vw, 26px);
  border-top: 1px solid var(--line); }
.eb-data li:first-child { border-top: 0; }
.eb-bn { font-family: var(--font-display); font-weight: 600; font-size: var(--fs-h3); line-height: 1.1;
  letter-spacing: -0.02em; color: var(--coral-deep); }
.eb-bw { font-size: var(--fs-body); line-height: 1.5; color: var(--ink); }
.eb-bwhen { font-size: var(--fs-eyebrow); line-height: 1.5; color: var(--muted); }
.eb-foot { margin: 0; padding: 14px clamp(18px, 2vw, 26px); border-top: 1px solid var(--line);
  font-size: var(--fs-eyebrow); color: var(--muted); line-height: 1.5; }

/* The two-column body: a pinned contents rail and a document measure. */
.eb-body { display: grid; grid-template-columns: 214px minmax(0, 1fr); gap: clamp(30px, 4vw, 72px);
  padding: clamp(44px, 5vw, 76px) 0 0; align-items: start; }
.eb-toc { position: sticky; top: 92px; }
.eb-toc p { font-family: var(--font-body); font-size: var(--fs-eyebrow); font-weight: 600;
  letter-spacing: 0.12em; text-transform: uppercase; color: var(--muted); line-height: 1.5;
  padding-bottom: 10px; border-bottom: 1px solid var(--line); }
.eb-toc ol { list-style: none; margin: 10px 0 0; padding: 0; counter-reset: tc; }
.eb-toc li { counter-increment: tc; }
.eb-toc a { display: grid; grid-template-columns: 2.1rem 1fr; gap: 4px; padding: 9px 0;
  font-size: var(--fs-small); line-height: 1.4; color: var(--body); text-decoration: none;
  border-bottom: 1px solid rgba(46,42,39,0.06); }
.eb-toc a::before { content: counter(tc, decimal-leading-zero); font-family: var(--font-display);
  color: var(--muted); }
.eb-toc a:hover { color: var(--coral-deep); }

.eb-sec { padding-bottom: clamp(40px, 4.6vw, 64px); }
.eb-sec + .eb-sec { border-top: 1px solid var(--line); padding-top: clamp(40px, 4.6vw, 64px); }
.eb-num { font-family: var(--font-display); font-size: var(--fs-small); color: var(--coral-deep);
  letter-spacing: 0.04em; }
.eb-h2 { font-family: var(--font-display); font-weight: 500; font-size: var(--fs-h2); line-height: 1.15;
  letter-spacing: -0.015em; margin: 6px 0 clamp(16px, 1.8vw, 22px); max-width: 26ch; }
.eb-sec p { font-size: var(--fs-body); line-height: 1.65; color: var(--body); max-width: 68ch; }
.eb-sec p + p { margin-top: 1em; }
.eb-sec p strong { color: var(--ink); font-weight: 600; }

.eb-ws { list-style: none; margin: clamp(18px, 2vw, 26px) 0 0; padding: 0; counter-reset: wb; }
.eb-ws li { counter-increment: wb; display: grid; grid-template-columns: 2.6rem minmax(0, 1fr);
  gap: 0 18px; padding: 18px 0; border-top: 1px solid var(--line); }
.eb-ws li:last-child { border-bottom: 1px solid var(--line); }
.eb-ws li::before { content: counter(wb, decimal-leading-zero); font-family: var(--font-display);
  font-size: var(--fs-body); color: var(--muted); grid-row: 1 / span 2; line-height: 1.5; }
.eb-ws h3 { grid-column: 2; font-size: var(--fs-body); font-weight: 600; font-family: var(--font-body);
  color: var(--ink); margin: 0 0 5px; line-height: 1.4; }
.eb-ws p { grid-column: 2; margin: 0; max-width: 62ch; }

.eb-ladder { list-style: none; margin: clamp(18px, 2vw, 26px) 0 0; padding: 0; }
.eb-ladder li { display: grid; grid-template-columns: 7rem minmax(0, 1fr); gap: 18px; padding: 16px 0;
  border-top: 1px solid var(--line); align-items: baseline; }
.eb-ladder li:last-child { border-bottom: 1px solid var(--line); }
.eb-ld-when { font-family: var(--font-body); font-size: var(--fs-eyebrow); font-weight: 600;
  letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); line-height: 1.6; }
.eb-ld-t { font-size: var(--fs-body); font-weight: 600; color: var(--ink); line-height: 1.4; }
.eb-ladder p { margin: 5px 0 0; font-size: var(--fs-small); }

.eb-ba { margin: clamp(18px, 2vw, 26px) 0 0; }
.eb-ba-h { display: grid; grid-template-columns: 1fr 1fr; gap: clamp(16px, 2.4vw, 36px); padding: 0 0 10px;
  border-bottom: 1px solid var(--ink); }
.eb-ba-h span { font-family: var(--font-body); font-size: var(--fs-eyebrow); font-weight: 600;
  letter-spacing: 0.12em; text-transform: uppercase; color: var(--muted); line-height: 1.5; }
.eb-ba ul { list-style: none; margin: 0; padding: 0; }
.eb-ba li { display: grid; grid-template-columns: 1fr 1fr; gap: clamp(16px, 2.4vw, 36px);
  padding: 14px 0; border-bottom: 1px solid var(--line); font-size: var(--fs-small); line-height: 1.5; }
.eb-ba li span:first-child { color: var(--muted); }
.eb-ba li span:last-child { color: var(--ink); }

.eb-close { margin: clamp(30px, 3.4vw, 46px) 0 0; padding: clamp(22px, 2.6vw, 32px);
  border-left: 3px solid var(--coral); background: rgba(255,255,255,0.5); }
.eb-close p { font-family: var(--font-display); font-size: var(--fs-h4); line-height: 1.45;
  color: var(--ink); margin: 0; max-width: 46ch; }

@media (max-width: 960px) {
  .eb-body { grid-template-columns: 1fr; gap: 26px; }
  .eb-toc { position: static; }
  .eb-toc ol { display: flex; flex-wrap: wrap; gap: 0 18px; }
  .eb-toc a { border-bottom: 0; }
  .eb-data li { grid-template-columns: 6rem minmax(0, 1fr); }
  .eb-bwhen { grid-column: 2; }
}
@media (max-width: 620px) {
  .eb-ba-h, .eb-ba li { grid-template-columns: 1fr; gap: 5px; }
  .eb-ladder li { grid-template-columns: 1fr; gap: 4px; }
}
'''

TOC = [('glance', 'Engagement summary'), ('context', 'Business context'), ('role', 'Role and scope'),
       ('work', 'The workstreams'), ('changed', 'What changed'), ('outcomes', 'Outcomes')]


def direction_b():
    glance = '\n'.join('          <div><dt>%s</dt><dd>%s</dd></div>' % (k, v) for k, v in META)
    data = '\n'.join('          <li><span class="eb-bn">%s</span><span class="eb-bw">%s</span>'
                     '<span class="eb-bwhen">%s</span></li>' % r for r in RESULTS)
    toc = '\n'.join('          <li><a href="#%s">%s</a></li>' % t for t in TOC)
    ws = '\n'.join('            <li><h3>%s</h3><p>%s</p></li>' % (h, b) for h, b in WORK)
    ladder = '\n'.join('            <li><span class="eb-ld-when">%s</span><div>'
                       '<span class="eb-ld-t">%s</span><p>%s</p></div></li>' % r for r in LADDER)
    ba = '\n'.join('              <li><span>%s</span><span>%s</span></li>' % r for r in BA)
    role = '\n'.join('          <p>%s</p>' % p for p in ROLE_BODY)
    insight = '\n'.join('          <p>%s</p>' % p for p in INSIGHT_BODY)

    body = '''
  <div class="eb-shell">

    <header class="eb-head">
      <p class="eb-eyebrow">%(eyebrow)s</p>
      <h1 class="eb-h1">%(h1)s</h1>
      <p class="eb-deck">%(deck)s</p>
    </header>

    <section class="eb-glance" id="glance" aria-labelledby="eb-g">
      <p class="eb-glance-h" id="eb-g">Engagement summary</p>
      <dl>
%(glance)s
      </dl>
    </section>

    <section class="eb-data" aria-labelledby="eb-d">
      <p class="eb-data-h" id="eb-d">Selected outcomes</p>
      <ul>
%(data)s
      </ul>
      <p class="eb-foot">%(note)s</p>
    </section>

    <div class="eb-body">
      <nav class="eb-toc" aria-label="Contents">
        <p>Contents</p>
        <ol>
%(toc)s
        </ol>
      </nav>

      <div>
        <section class="eb-sec" id="context">
          <p class="eb-num">01</p>
          <h2 class="eb-h2">The business context</h2>
%(insight_body)s
        </section>

        <section class="eb-sec" id="role">
          <p class="eb-num">02</p>
          <h2 class="eb-h2">Role and scope</h2>
%(role)s
          <ol class="eb-ladder">
%(ladder)s
          </ol>
        </section>

        <section class="eb-sec" id="work">
          <p class="eb-num">03</p>
          <h2 class="eb-h2">Five workstreams, and what each one turned on</h2>
          <ol class="eb-ws">
%(ws)s
          </ol>
        </section>

        <section class="eb-sec" id="changed">
          <p class="eb-num">04</p>
          <h2 class="eb-h2">What changed</h2>
          <div class="eb-ba">
            <div class="eb-ba-h"><span>The starting point</span><span>The direction</span></div>
            <ul>
%(ba)s
            </ul>
          </div>
        </section>

        <section class="eb-sec" id="outcomes">
          <p class="eb-num">05</p>
          <h2 class="eb-h2">Outcomes, and what sits behind them</h2>
          <p>%(extra)s</p>
          <div class="eb-close"><p>&#8220;%(close)s&#8221;</p></div>
        </section>
      </div>
    </div>

  </div>
''' % dict(eyebrow=EYEBROW, h1=H1, deck=DECK, glance=glance, data=data, note=RESULTS_NOTE,
           toc=toc, insight_body=insight, role=role, ladder=ladder, ws=ws, ba=ba,
           extra=EXTRA, close=CLOSE)
    page('concept-b-consulting', 'Concept B: boutique strategy consulting',
         'Concept B &middot; Boutique consulting', B_CSS, body)


# ============================================================ DIRECTION C
# Contemporary executive personal brand. Her voice leads, the numbers are
# large and confident, and the page moves through contained pastel panels
# rather than down one column. The argument of this direction is that a
# recruiter decides in eight seconds, so the biggest commercial facts and
# the progression should be unmissable before any prose is read. The most
# colour of the three, and the only one with a visual spine.

C_CSS = '''
.ec-wrap { max-width: 1240px; margin: 0 auto; padding: 0 clamp(20px, 4vw, 56px); }
/* The hero runs EDGE TO EDGE, which is the single biggest reason the
   first draft felt weak at desktop width: a contained panel floating
   inside a 1240 wrap inside a 1440 viewport reads as a card on a page
   rather than as the top of one. The gradient now anchors the screen,
   as it does on the homepage.
   It is also two columns. The headline figure was below the fold,
   which meant the strongest commercial fact on the site arrived after
   a scroll. A recruiter now gets the claim and the proof of it in one
   view, with the climb underneath. (Amber: "the desktop still feels
   weak", 2026-12-10.) */
/* NO BACKGROUND. The aura behind the page is the brand gradient and it
   is shared; a hero does not grow its own. */
.ec-hero { padding: clamp(44px, 6vw, 104px) 0 clamp(44px, 5.4vw, 92px);
  margin-bottom: clamp(26px, 3vw, 44px); }
.ec-hero-grid { max-width: 1240px; margin: 0 auto; padding: 0 clamp(20px, 4vw, 56px);
  display: grid; grid-template-columns: minmax(0, 1.08fr) minmax(0, 0.92fr);
  gap: clamp(32px, 5vw, 86px); align-items: center; }
.ec-panel { border-radius: var(--radius); padding: clamp(34px, 4.4vw, 72px); }
.ec-eyebrow { font-family: var(--font-body); font-size: var(--fs-eyebrow); font-weight: 600;
  letter-spacing: 0.14em; text-transform: uppercase; color: var(--ink); line-height: 1.5; opacity: 0.72; }
.ec-h1 { font-family: var(--font-display); font-weight: 500; font-size: clamp(36px, 5.6vw, 82px);
  line-height: 1.0; letter-spacing: -0.034em; margin: 18px 0 0; max-width: 15ch; }
.ec-deck { font-size: var(--fs-h4); line-height: 1.5; color: var(--body); max-width: 46ch; margin: 24px 0 0; }
.ec-tags { display: flex; flex-wrap: wrap; gap: 8px; margin: clamp(26px, 3vw, 38px) 0 0; list-style: none;
  padding: 0; }
.ec-tags li { background: rgba(255, 255, 255, 0.52); border: 1px solid var(--line);
  border-radius: 999px; padding: 7px 16px;
  font-family: var(--font-body); font-size: var(--fs-eyebrow); font-weight: 600; color: var(--ink);
  line-height: 1.5; }

/* The proof, in the hero. */
/* The white card from §8: --bg-raised, 1px --line, 24px. */
.ec-proof { background: var(--bg-raised); border: 1px solid var(--line);
  border-radius: var(--radius); padding: clamp(28px, 3.2vw, 46px); }
.ec-proof-n { display: block; font-family: var(--font-display); font-weight: 600;
  font-size: clamp(64px, 9vw, 132px); line-height: 0.86; letter-spacing: -0.045em; color: var(--ink); }
.ec-proof-w { display: block; margin-top: 18px; font-size: var(--fs-h4); line-height: 1.32;
  color: var(--ink); max-width: 20ch; }
.ec-proof-when { display: block; margin-top: 10px; font-size: var(--fs-small); line-height: 1.5;
  color: var(--body); }
.ec-climb { list-style: none; margin: clamp(22px, 2.4vw, 30px) 0 0; padding: clamp(20px, 2.2vw, 26px) 0 0;
  border-top: 1px solid rgba(46,42,39,0.14); display: grid; gap: 10px; }
.ec-climb li { display: grid; grid-template-columns: 4.6rem minmax(0, 1fr); gap: 12px; align-items: baseline; }
.ec-climb span:first-child { font-family: var(--font-body); font-size: var(--fs-eyebrow); font-weight: 600;
  letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); line-height: 1.5; }
.ec-climb span:last-child { font-size: var(--fs-small); line-height: 1.45; color: var(--ink); }
.ec-climb li:last-child span:last-child { font-weight: 600; }

/* The numbers, as slabs. Unmissable, and first. */
/* The headline figure takes the width and reads across it: numeral
   left, what it measures right. The other three sit equal beneath.
   The first draft gave the full width to 421% AND to 30%, which handed
   the most space on the page to its weakest figure and left both slabs
   two-thirds empty. */
.ec-slabs { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: clamp(12px, 1.4vw, 18px); margin: clamp(16px, 1.8vw, 22px) 0 0; }
/* A white card's shape: --radius and a --line hairline. The slabs
   were borderless with an invented radius, which is the one thing §8
   says to prefer against: background contrast and fine borders over
   shadow and radius. */
.ec-slab { border-radius: var(--radius); border: 1px solid var(--line);
  padding: clamp(24px, 2.8vw, 40px); }
.ec-slab:nth-child(1) { background: rgba(252,228,196,0.5); }
.ec-slab:nth-child(2) { background: rgba(251,213,228,0.46); }
.ec-slab:nth-child(3) { background: rgba(217,239,211,0.5); }
.ec-n { display: block; font-family: var(--font-display); font-weight: 600;
  font-size: clamp(40px, 4.4vw, 62px); line-height: 0.92; letter-spacing: -0.04em; color: var(--ink); }
.ec-w { display: block; margin-top: 16px; font-size: var(--fs-body); line-height: 1.4; color: var(--ink);
  max-width: 26ch; }
.ec-when { display: block; margin-top: 10px; font-size: var(--fs-eyebrow); line-height: 1.5; color: var(--body); }
.ec-note { margin: clamp(16px, 1.8vw, 22px) 0 0; font-size: var(--fs-small); color: var(--muted);
  line-height: 1.55; max-width: 76ch; }

.ec-sec { padding: clamp(54px, 6.4vw, 96px) 0 0; }
.ec-split { display: grid; grid-template-columns: minmax(0, 0.82fr) minmax(0, 1.18fr);
  gap: clamp(26px, 4vw, 72px); align-items: start; }
.ec-split .ec-h2 { margin-bottom: 0; }
.ec-split .ec-read { max-width: 60ch; }
@media (max-width: 900px) { .ec-split { grid-template-columns: 1fr; gap: 20px; } }
.ec-kicker { font-family: var(--font-body); font-size: var(--fs-eyebrow); font-weight: 600;
  letter-spacing: 0.14em; text-transform: uppercase; color: var(--coral-deep); line-height: 1.5; }
.ec-h2 { font-family: var(--font-display); font-weight: 500; font-size: clamp(28px, 3.4vw, 44px);
  line-height: 1.12; letter-spacing: -0.022em; margin: 10px 0 clamp(20px, 2.2vw, 30px); max-width: 24ch; }
.ec-read { max-width: 66ch; }
.ec-read p { font-size: var(--fs-body); line-height: 1.68; color: var(--body); }
.ec-read p + p { margin-top: 1.05em; }
.ec-read p strong { color: var(--ink); font-weight: 600; }

/* The spine. The progression as a vertical timeline, which is the one
   executive signal on this page that had no visual form at all. */
.ec-spine { list-style: none; margin: clamp(26px, 3vw, 40px) 0 0; padding: 0 0 0 clamp(26px, 3vw, 40px);
  position: relative; }
/* --line, not a coral gradient. Coral means interaction and nothing
   else: not dividers, not decoration (DIGITAL-SYSTEM.md §2). The marks
   on it use --lavender-mark, whose documented job is decorative
   strokes. */
.ec-spine::before { content: ""; position: absolute; left: 7px; top: 10px; bottom: 10px; width: 2px;
  background: var(--line); border-radius: 2px; }
.ec-spine li { position: relative; padding: 0 0 clamp(24px, 2.8vw, 36px); }
.ec-spine li:last-child { padding-bottom: 0; }
.ec-spine li::before { content: ""; position: absolute; left: calc(-1 * clamp(26px, 3vw, 40px) + 1px);
  top: 8px; width: 16px; height: 16px; border-radius: 50%; background: var(--bg);
  border: 3px solid var(--lavender-mark, #8579C9); }
/* The last stop is filled rather than recoloured: it is where she is
   now. Two more accent colours here would have been a third colour-coded
   set, which the two-set cap does not allow. */
.ec-spine li:last-child::before { background: var(--lavender-mark, #8579C9); }
.ec-sp-when { font-family: var(--font-body); font-size: var(--fs-eyebrow); font-weight: 600;
  letter-spacing: 0.1em; text-transform: uppercase; color: var(--muted); line-height: 1.5; }
.ec-sp-t { display: block; font-family: var(--font-display); font-size: var(--fs-h3); line-height: 1.2;
  color: var(--ink); margin: 6px 0 8px; }
.ec-spine p { font-size: var(--fs-body); line-height: 1.55; color: var(--body); margin: 0; max-width: 54ch; }

/* Workstreams as soft cards, two up. More colour than A or B. */
.ec-ws { list-style: none; margin: clamp(26px, 3vw, 38px) 0 0; padding: 0; display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr)); gap: clamp(12px, 1.4vw, 18px); counter-reset: wc; }
/* The warm card from §8: rgba(255,255,255,0.52), 1px --line, 16px.
   The alpha and the radius were both invented. */
.ec-ws li { counter-increment: wc; background: rgba(255, 255, 255, 0.52);
  border: 1px solid var(--line); border-radius: 16px; padding: clamp(22px, 2.4vw, 32px); }
.ec-ws li:first-child { grid-column: span 2; background: rgba(218, 212, 245, 0.38); }
.ec-ws li::before { content: counter(wc, decimal-leading-zero); display: block;
  font-family: var(--font-display); font-size: var(--fs-h4); color: var(--coral-deep); line-height: 1;
  margin-bottom: 12px; }
.ec-ws h3 { font-family: var(--font-display); font-weight: 500; font-size: var(--fs-h3); line-height: 1.22;
  letter-spacing: -0.012em; margin: 0 0 9px; }
.ec-ws p { font-size: var(--fs-body); line-height: 1.6; color: var(--body); margin: 0; }

.ec-ba-panel { background: rgba(255, 255, 255, 0.52); }
.ec-ba { list-style: none; margin: clamp(18px, 2vw, 26px) 0 0; padding: 0; }
.ec-ba li { display: grid; grid-template-columns: 1fr 24px 1fr; gap: clamp(14px, 2vw, 28px);
  align-items: center; padding: clamp(14px, 1.6vw, 20px) 0; border-top: 1px solid var(--line); }
.ec-ba li:first-child { border-top: 0; }
.ec-ba-arrow { color: var(--coral-deep); text-align: center; font-size: var(--fs-small); }
.ec-ba-was { color: var(--muted); font-size: var(--fs-body); line-height: 1.5; }
.ec-ba-now { color: var(--ink); font-size: var(--fs-body); line-height: 1.5; font-weight: 500; }

/* The closing beat is the quote card the rest of the site uses, with
   .cst-reflect for the space above it. No label and no attribution
   foot. A bespoke dark slab was the first draft and Amber was right to
   send it back: the component already exists and the page should not
   invent a second one for the same job (2026-12-10). */
.ec-wrap .quote-card { max-width: 640px; }
.ec-wrap .cst-reflect { margin: clamp(54px, 6.4vw, 96px) 0 0; }

@media (max-width: 980px) { .ec-hero-grid { grid-template-columns: 1fr; gap: 30px; } }
@media (max-width: 860px) {
  .ec-slabs, .ec-ws { grid-template-columns: 1fr; }
  .ec-slab:nth-child(n), .ec-ws li:first-child { grid-column: auto; }
  .ec-ba li { grid-template-columns: 1fr; gap: 4px; }
  .ec-ba-arrow { display: none; }
}
'''

TAGS = ['Organizational design', 'Operating model', 'Marketing intelligence', 'Investment planning',
        'Executive leadership']


def direction_c():
    lead = RESULTS[0]
    # The other three. The headline figure is in the hero now.
    slabs = '\n'.join(
        '        <div class="ec-slab"><span class="ec-n">%s</span><span class="ec-w">%s</span>'
        '<span class="ec-when">%s</span></div>' % r for r in RESULTS[1:])
    climb = '\n'.join('            <li><span>%s</span><span>%s</span></li>'
                      % (w, t.replace(' &amp; Enablement', '')) for w, t, _ in LADDER)
    tags = '\n'.join('          <li>%s</li>' % t for t in TAGS)
    spine = '\n'.join('        <li><span class="ec-sp-when">%s</span><span class="ec-sp-t">%s</span>'
                      '<p>%s</p></li>' % r for r in LADDER)
    ws = '\n'.join('        <li><h3>%s</h3><p>%s</p></li>' % (h, b) for h, b in WORK)
    ba = '\n'.join('          <li><span class="ec-ba-was">%s</span>'
                   '<span class="ec-ba-arrow" aria-hidden="true">&rarr;</span>'
                   '<span class="ec-ba-now">%s</span></li>' % r for r in BA)
    role = '\n'.join('        <p>%s</p>' % p for p in ROLE_BODY)
    insight = '\n'.join('        <p>%s</p>' % p for p in INSIGHT_BODY)

    body = '''
  <header class="ec-hero">
      <div class="ec-hero-grid">
        <div>
          <p class="ec-eyebrow">%(eyebrow)s</p>
          <h1 class="ec-h1">%(h1)s</h1>
          <p class="ec-deck">%(deck)s</p>
          <ul class="ec-tags">
%(tags)s
          </ul>
        </div>
        <div class="ec-proof">
          <span class="ec-proof-n">%(ln)s</span>
          <span class="ec-proof-w">%(lw)s</span>
          <span class="ec-proof-when">%(lwhen)s</span>
          <ul class="ec-climb">
%(climb)s
          </ul>
        </div>
      </div>
  </header>

  <div class="ec-wrap">

    <section aria-labelledby="ec-r">
      <h2 id="ec-r" class="visually-hidden">Selected outcomes</h2>
      <div class="ec-slabs">
%(slabs)s
      </div>
      <p class="ec-note">%(note)s</p>
    </section>

    <section class="ec-sec">
      <div class="ec-split">
        <div>
          <p class="ec-kicker">The context</p>
          <h2 class="ec-h2">%(insight)s</h2>
        </div>
        <div class="ec-read">
%(insight_body)s
        </div>
      </div>
    </section>

    <section class="ec-sec">
      <div class="ec-split">
        <div>
          <p class="ec-kicker">The role</p>
          <h2 class="ec-h2">Evolving the marketing function</h2>
        </div>
        <div class="ec-read">
%(role)s
        </div>
      </div>
      <ol class="ec-spine">
%(spine)s
      </ol>
    </section>

    <section class="ec-sec">
      <p class="ec-kicker">The work</p>
      <h2 class="ec-h2">Five workstreams, and what each one turned on</h2>
      <ol class="ec-ws">
%(ws)s
      </ol>
    </section>

    <section class="ec-sec">
      <div class="ec-split">
        <div>
          <p class="ec-kicker">What changed</p>
          <h2 class="ec-h2">The starting point, and the direction</h2>
        </div>
        <div class="ec-read"><p>%(extra)s</p></div>
      </div>
      <div class="ec-ba-panel" style="margin-top:clamp(22px,2.6vw,32px);border-radius:var(--radius);border:1px solid var(--line);padding:clamp(22px,2.6vw,38px)">
        <ul class="ec-ba">
%(ba)s
        </ul>
      </div>
    </section>

    <figure class="quote-card cst-reflect q-lavender">
      <blockquote>%(close)s</blockquote>
    </figure>

  </div>
''' % dict(eyebrow=EYEBROW, h1=H1, deck=DECK, tags=tags, slabs=slabs, note=RESULTS_NOTE,
           insight=INSIGHT, insight_body=insight, role=role, spine=spine, ws=ws, ba=ba,
           extra=EXTRA, close=CLOSE, ln=lead[0], lw=lead[1], lwhen=lead[2], climb=climb)
    page('concept-c-personal-brand', 'Concept C: contemporary executive personal brand',
         'Concept C &middot; Executive personal brand', C_CSS, body)




# ====================================================== DIRECTION C, iter 2
# Amber, 2026-12-10: "This design direction is significantly stronger. Use
# it as the foundation for the next iteration rather than starting over."
# Preserved: the gradient hero (the real aura), the prominent 421%, the
# three pastel metric cards, the editorial type, the warm ground, the
# asymmetric two-column layouts.

# What the function does day to day. ALL VERIFIED FROM THE RESUME: "Lead
# full-funnel demand generation, brand positioning, product launches,
# website strategy, and CRM initiatives", "Develop targeted ABM campaigns
# and outbound sales sequences, partnering with Sales", core expertise
# "Go-to-Market Strategy", and the title itself, Growth Marketing AND
# ENABLEMENT. Nothing here is invented, which is what lets the diagram
# answer Amber's note that demand generation, go-to-market and sales
# enablement must stay represented.
FUNCTION_AREAS = ['Go-to-market strategy', 'Demand generation', 'Brand and positioning',
                  'Product launches', 'Website and conversion', 'CRM and lifecycle',
                  'Sales enablement']

HERO_ROLE = 'Vice President, Growth Marketing &amp; Enablement'
HERO_META = [('Context', 'Senior in-house marketing leadership'),
             ('Scope', 'The whole marketing function'),
             ('Period', 'December 2023 to present'),
             ('Focus', 'Organizational design, operating model, marketing intelligence, investment planning')]

EVIDENCE_NOTE = ('The model above is the anonymized version of the one I work from. It names no '
                 'company, carries no client data and reproduces no internal document. What it '
                 'shows is the shape of the argument: the function on top, and the five things '
                 'underneath that decide whether it holds.')

C2_CSS = '''
.ec-wrap { max-width: 1240px; margin: 0 auto; padding: 0 clamp(20px, 4vw, 56px); }

/* ---- hero. Shorter, and the title carries. ---- */
.ec-hero { padding: clamp(30px, 3.4vw, 54px) 0 clamp(34px, 4vw, 64px); }
.ec-back { display: inline-block; font-family: var(--font-body); font-size: var(--fs-eyebrow);
  font-weight: 600; letter-spacing: 0.06em; text-transform: uppercase; color: var(--muted);
  text-decoration: none; padding: 12px 0; margin-top: -12px; }
.ec-back:hover { color: var(--coral-deep); }
.ec-hero-grid { display: grid; grid-template-columns: minmax(0, 1.1fr) minmax(0, 0.9fr);
  gap: clamp(30px, 4.4vw, 76px); align-items: center; margin-top: 10px; }
.ec-eyebrow { font-family: var(--font-body); font-size: var(--fs-eyebrow); font-weight: 600;
  letter-spacing: 0.14em; text-transform: uppercase; color: var(--muted); line-height: 1.5; }
.ec-h1 { font-family: var(--font-display); font-weight: 500; font-size: clamp(34px, 4.8vw, 70px);
  line-height: 1.02; letter-spacing: -0.032em; margin: 14px 0 0; max-width: 16ch; }
/* The title line, which is what a recruiter is looking for and which the
   last pass buried in a details card. */
.ec-role { display: flex; flex-wrap: wrap; align-items: baseline; gap: 6px 14px;
  margin: clamp(18px, 2vw, 24px) 0 0; padding-top: clamp(16px, 1.8vw, 22px);
  border-top: 1px solid var(--line); }
.ec-role strong { font-family: var(--font-display); font-weight: 500; font-size: var(--fs-h3);
  line-height: 1.25; color: var(--ink); }
.ec-role span { font-size: var(--fs-small); color: var(--muted); line-height: 1.5; }
.ec-deck { font-size: var(--fs-body); line-height: 1.6; color: var(--body); max-width: 50ch;
  margin: 18px 0 0; }

.ec-proof { background: var(--bg-raised); border: 1px solid var(--line); border-radius: var(--radius);
  padding: clamp(26px, 3vw, 40px); }
.ec-proof-n { display: block; font-family: var(--font-display); font-weight: 600;
  font-size: clamp(58px, 7.6vw, 112px); line-height: 0.86; letter-spacing: -0.045em; color: var(--ink); }
.ec-proof-w { display: block; margin-top: 16px; font-size: var(--fs-h4); line-height: 1.32;
  color: var(--ink); max-width: 22ch; }
.ec-proof-when { display: block; margin-top: 9px; font-size: var(--fs-small); line-height: 1.5;
  color: var(--body); }
/* Project metadata, where the miniature timeline used to be. The timeline
   belongs beside the leadership narrative, not twice on one page. */
.ec-pmeta { margin: clamp(20px, 2.2vw, 28px) 0 0; padding-top: clamp(18px, 2vw, 24px);
  border-top: 1px solid var(--line); display: grid; gap: 12px; }
.ec-pmeta div { display: grid; grid-template-columns: 5.2rem minmax(0, 1fr); gap: 14px;
  align-items: baseline; }
.ec-pmeta dt { font-family: var(--font-body); font-size: var(--fs-eyebrow); font-weight: 600;
  letter-spacing: 0.08em; text-transform: uppercase; color: var(--muted); line-height: 1.5; }
.ec-pmeta dd { margin: 0; font-size: var(--fs-small); line-height: 1.45; color: var(--ink); }

/* ---- the three supporting figures ---- */
.ec-slabs { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr));
  gap: clamp(12px, 1.4vw, 18px); }
.ec-slab { border-radius: var(--radius); border: 1px solid var(--line);
  padding: clamp(22px, 2.6vw, 36px); }
/* Pastels, restored at Amber's instruction. She looked at the all-white
   version and called the page "overly restrained": she is right that
   the personality went with them. They are atmosphere, not a code, and
   §2 says that is what the pastels are for. */
.ec-slab:nth-child(1) { background: rgba(252, 228, 196, 0.5); }
.ec-slab:nth-child(2) { background: rgba(251, 213, 228, 0.46); }
.ec-slab:nth-child(3) { background: rgba(217, 239, 211, 0.5); }
.ec-n { display: block; font-family: var(--font-display); font-weight: 600;
  font-size: clamp(38px, 4.2vw, 58px); line-height: 0.92; letter-spacing: -0.04em; color: var(--ink); }
.ec-w { display: block; margin-top: 14px; font-size: var(--fs-body); line-height: 1.4; color: var(--ink);
  max-width: 26ch; }
.ec-when { display: block; margin-top: 9px; font-size: var(--fs-eyebrow); line-height: 1.5; color: var(--body); }
.ec-note { margin: clamp(14px, 1.6vw, 20px) 0 0; font-size: var(--fs-small); color: var(--muted);
  line-height: 1.55; max-width: 76ch; }

/* ---- sections ---- */
.ec-sec { padding: clamp(50px, 6vw, 88px) 0 0; }
.ec-kicker { font-family: var(--font-body); font-size: var(--fs-eyebrow); font-weight: 600;
  letter-spacing: 0.14em; text-transform: uppercase; color: var(--muted); line-height: 1.5; }
.ec-h2 { font-family: var(--font-display); font-weight: 500; font-size: clamp(27px, 3.3vw, 44px);
  line-height: 1.12; letter-spacing: -0.022em; margin: 10px 0 clamp(18px, 2vw, 26px); max-width: 24ch; }
.ec-split { display: grid; grid-template-columns: minmax(0, 0.84fr) minmax(0, 1.16fr);
  gap: clamp(24px, 4vw, 68px); align-items: start; }
.ec-split .ec-h2 { margin-bottom: 0; }
.ec-read { max-width: 62ch; }
.ec-read p { font-size: var(--fs-body); line-height: 1.68; color: var(--body); }
.ec-read p + p { margin-top: 1.05em; }
.ec-read p strong { color: var(--ink); font-weight: 600; }
/* A pull line inside the narrative, which is where the closing quote
   belongs now rather than in a card of its own at the end. */
.ec-pull { margin: clamp(26px, 3vw, 38px) 0 0; padding-left: clamp(18px, 2vw, 26px);
  border-left: 2px solid var(--lavender); }
.ec-pull p { font-family: var(--font-display); font-weight: 400; font-size: var(--fs-h3);
  line-height: 1.35; letter-spacing: -0.012em; color: var(--ink); margin: 0; max-width: 34ch; }

/* ---- leadership: narrative and the climb, side by side ---- */
.ec-lead { display: grid; grid-template-columns: minmax(0, 1.06fr) minmax(0, 0.94fr);
  gap: clamp(26px, 4vw, 64px); align-items: start; margin-top: clamp(20px, 2.4vw, 30px); }
.ec-spine { list-style: none; margin: 0; padding: 0 0 0 clamp(24px, 2.6vw, 32px); position: relative; }
.ec-spine::before { content: ""; position: absolute; left: 7px; top: 12px; bottom: 12px; width: 2px;
  background: var(--line); border-radius: 2px; }
.ec-spine li { position: relative; padding: 0 0 clamp(22px, 2.6vw, 32px); }
.ec-spine li:last-child { padding-bottom: 0; }
.ec-spine li::before { content: ""; position: absolute; left: calc(-1 * clamp(24px, 2.6vw, 32px) + 1px);
  top: 7px; width: 16px; height: 16px; border-radius: 50%; background: var(--bg);
  border: 3px solid var(--lavender-mark, #8579C9); }
.ec-spine li:last-child::before { background: var(--lavender-mark, #8579C9); }
.ec-sp-when { font-family: var(--font-body); font-size: var(--fs-eyebrow); font-weight: 600;
  letter-spacing: 0.1em; text-transform: uppercase; color: var(--muted); line-height: 1.5; }
.ec-sp-t { display: block; font-family: var(--font-display); font-size: var(--fs-h4); line-height: 1.25;
  color: var(--ink); margin: 5px 0 7px; }
.ec-spine p { font-size: var(--fs-small); line-height: 1.55; color: var(--body); margin: 0; }
'''

C2_CSS += '''
/* ---- "Building the function" ----
   Five areas, five DIFFERENT compositions. The version before this had
   five identical numbered rows, which Amber called text-heavy and
   restrained, and she was right: a list is not a rhythm. Each area now
   gets the shape its content deserves, and colour blocking marks the
   two that carry evidence.
   No theoretical diagram. Nothing fabricated. */
.bf { list-style: none; margin: clamp(26px, 3vw, 42px) 0 0; padding: 0; display: grid;
  gap: clamp(16px, 2vw, 28px); }
.bf-n { font-family: var(--font-body); font-size: var(--fs-eyebrow); font-weight: 600;
  letter-spacing: 0.12em; text-transform: uppercase; color: var(--muted); line-height: 1.5; }
.bf-h { font-family: var(--font-display); font-weight: 500; line-height: 1.16;
  letter-spacing: -0.018em; margin: 8px 0 0; }
.bf p { font-size: var(--fs-body); line-height: 1.64; color: var(--body); }
.bf p + p { margin-top: 0.95em; }
.bf p strong { color: var(--ink); font-weight: 600; }

/* 01 — the opener. Wide, no container, heading left and copy right. */
.bf-open { display: grid; grid-template-columns: minmax(0, 0.82fr) minmax(0, 1.18fr);
  gap: clamp(24px, 4vw, 66px); align-items: start; padding: clamp(6px, 1vw, 12px) 0 clamp(20px, 2.4vw, 32px); }
.bf-open .bf-h { font-size: clamp(27px, 3.2vw, 42px); max-width: 15ch; }
.bf-open .bf-copy { max-width: 60ch; }

/* 02 — a lavender block, the application preview beside the copy. */
.bf-block { border-radius: var(--radius); padding: clamp(26px, 3.2vw, 48px); }
.bf-lav { background: rgba(218, 212, 245, 0.42); }
.bf-peach { background: rgba(252, 228, 196, 0.46); }
.bf-sage { background: rgba(217, 239, 211, 0.46); }
.bf-two { display: grid; grid-template-columns: minmax(0, 1.04fr) minmax(0, 0.96fr);
  gap: clamp(24px, 3.4vw, 54px); align-items: center; }
.bf-block .bf-h { font-size: var(--fs-h3); max-width: 18ch; }
.bf-block .bf-copy { margin-top: clamp(14px, 1.6vw, 18px); max-width: 52ch; }

/* The preview. A still, which is the thing to look at; the recording
   opens from it. Amber asked for a meaningful preview AND decided this
   morning that a walkthrough does not sit inline, so the still IS the
   trigger and the video stays in the lightbox. */
.bf-prev { margin: 0; }
.bf-prev a { display: block; border-radius: 14px; overflow: hidden; border: 1px solid var(--line);
  background: var(--bg-raised); position: relative;
  transition: transform 0.2s var(--ease), border-color 0.2s var(--ease); }
.bf-prev a:hover { transform: translateY(-2px); border-color: rgba(46, 42, 39, 0.24); }
.bf-prev img { display: block; width: 100%; height: auto; }
.bf-prev .bf-play { position: absolute; left: 50%; top: 50%; transform: translate(-50%, -50%);
  background: var(--bg-raised); border: 1px solid var(--line); border-radius: 999px;
  padding: 10px 20px; font-family: var(--font-body); font-size: var(--fs-small); font-weight: 600;
  color: var(--ink); line-height: 1.5; white-space: nowrap; }
.bf-prev figcaption { margin-top: 10px; font-size: var(--fs-eyebrow); line-height: 1.5; color: var(--muted); }
.bf-link { margin: clamp(14px, 1.6vw, 18px) 0 0; }
.bf-link a { font-family: var(--font-body); font-size: var(--fs-small); font-weight: 600;
  color: var(--coral-deep); text-decoration: none;
  background-image: linear-gradient(var(--coral-deep), var(--coral-deep));
  background-repeat: no-repeat; background-size: 100% 1px; background-position: 0 100%;
  transition: background-size 0.2s var(--ease); }
.bf-link a:hover { background-size: 100% 2px; }

/* 03 — people. Its own shape: the copy, then what the work consisted
   of as a set of plain statements, no cards. */
.bf-people .bf-copy { max-width: 58ch; }
.bf-acts { list-style: none; margin: clamp(20px, 2.4vw, 30px) 0 0; padding: 0; display: grid;
  grid-template-columns: repeat(3, minmax(0, 1fr)); gap: clamp(16px, 2vw, 30px); }
.bf-acts li { padding-top: clamp(14px, 1.6vw, 18px); border-top: 2px solid var(--peach); }
.bf-acts strong { display: block; font-family: var(--font-display); font-weight: 500;
  font-size: var(--fs-h4); line-height: 1.22; color: var(--ink); }
.bf-acts span { display: block; margin-top: 7px; font-size: var(--fs-small); line-height: 1.5;
  color: var(--body); }

/* 04 — a quiet beat. Narrow measure, offset, no container at all. */
.bf-quiet { max-width: 58ch; margin-left: auto; padding: clamp(10px, 1.4vw, 18px) 0; }
.bf-quiet .bf-h { font-size: var(--fs-h3); max-width: 18ch; }
.bf-quiet .bf-copy { margin-top: clamp(12px, 1.4vw, 16px); }

/* 05 — commercial. The figures carry, at display scale. */
.bf-comm { display: grid; grid-template-columns: minmax(0, 1.05fr) minmax(0, 0.95fr);
  gap: clamp(24px, 3.4vw, 54px); align-items: center; }
.bf-figs { display: grid; gap: clamp(18px, 2.2vw, 28px); }
.bf-fig b { display: block; font-family: var(--font-display); font-weight: 600;
  font-size: clamp(40px, 4.6vw, 66px); line-height: 0.92; letter-spacing: -0.04em; color: var(--ink); }
.bf-fig span { display: block; margin-top: 10px; font-size: var(--fs-body); line-height: 1.4;
  color: var(--ink); max-width: 26ch; }
.bf-fig em { display: block; margin-top: 6px; font-size: var(--fs-eyebrow); line-height: 1.45;
  color: var(--muted); font-style: normal; }

@media (max-width: 900px) {
  .bf-open, .bf-two, .bf-comm { grid-template-columns: 1fr; gap: 20px; }
  .bf-acts { grid-template-columns: 1fr; gap: 18px; }
  .bf-quiet { margin-left: 0; }
}

/* ---- Section bands ----
   Amber: "I'm wondering if we should have the background on some
   sections a diff color or have a background to break up the long page.
   You have the habit of not having anything break up the content
   sections." She is right, and it is a habit: the page ran cream from
   the hero to the footer with nothing but hairlines between sections.
   The band is the translucent white seam the site already uses for
   .bridge and used to use for the outcome band, so it is not a new
   colour, and §7 of the system is explicit that the goal is deliberate
   rhythm rather than mechanical alternation. Two bands, on the two
   longest sections, which is where a reader most needs to be told that
   something has changed. */
.ec-band { background: rgba(255, 255, 255, 0.45); }
.ec-band + .ec-plain, .ec-plain + .ec-band { }
.ec-band .ec-sec { padding-top: clamp(50px, 6vw, 88px); }
.ec-band > .ec-wrap { padding-bottom: clamp(50px, 6vw, 88px); }

/* ---- before and after ----
   ONE grid, not two columns of independent lists. Separate lists meant
   row three on the left could sit beside row four on the right as soon
   as one line wrapped, which is exactly the misalignment Amber caught.
   Each pair is now a grid row, so they cannot drift. */
.ec-ba { display: grid; grid-template-columns: 1fr 1fr; gap: 0 clamp(12px, 1.4vw, 18px);
  margin: clamp(26px, 3vw, 40px) 0 0; align-items: stretch; }
.ec-col-h { font-family: var(--font-body); font-size: var(--fs-eyebrow); font-weight: 600;
  letter-spacing: 0.12em; text-transform: uppercase; line-height: 1.5; color: var(--muted);
  margin: 0; padding: clamp(18px, 2vw, 24px) clamp(20px, 2.4vw, 30px); }
.ec-ba > .ec-was { background: rgba(255, 255, 255, 0.52); }
.ec-ba > .ec-now { background: rgba(218, 212, 245, 0.38); color: var(--ink); }
.ec-ba > .ec-now.ec-col-h { color: var(--ink); }
.ec-ba > div { padding: clamp(13px, 1.5vw, 17px) clamp(20px, 2.4vw, 30px);
  font-size: var(--fs-body); line-height: 1.5; border-top: 1px solid var(--line); }
.ec-ba > .ec-col-h { border-top: 0; }
.ec-ba > .ec-was { color: var(--muted); }
.ec-ba > .ec-now { color: var(--ink); }
/* the corners, so the two columns still read as two blocks */
.ec-ba > :nth-child(1) { border-radius: var(--radius) 0 0 0; }
.ec-ba > :nth-child(2) { border-radius: 0 var(--radius) 0 0; }
.ec-ba > :nth-last-child(2) { border-radius: 0 0 0 var(--radius); }
.ec-ba > :last-child { border-radius: 0 0 var(--radius) 0; }

@media (max-width: 980px) {
  .ec-hero-grid, .ec-lead { grid-template-columns: 1fr; gap: 30px; }
  .ec-split { grid-template-columns: 1fr; gap: 18px; }
}
@media (max-width: 860px) {
  .ec-slabs { grid-template-columns: 1fr; }
  /* Stacked, the pairing is carried by order, so the two headers
     repeat rather than one column running under the other. */
  .ec-ba { grid-template-columns: 1fr; }
  .ec-ba > :nth-child(n) { border-radius: 0; }
  .ec-ba > :first-child { border-radius: var(--radius) var(--radius) 0 0; }
  .ec-ba > :last-child { border-radius: 0 0 var(--radius) var(--radius); }
}
'''


def shell_related():
    """The related-work panel, lifted from the live flagship.

    Amber asked to "restore the Related Work section within a softly
    colored rounded container". That component shipped this morning, so
    it is taken rather than rebuilt: the same markup, the same two cards
    chosen on complementary competency, the same "View all case
    studies" link.
    """
    src = open(os.path.join(ROOT, 'work-marketing-function-next-stage.html')).read()
    i = src.index('    <section class="cst-related"')
    j = src.index('</section>', src.index('cst-rel-all')) + len('</section>')
    return src[i:j]


# The real pre-footer CTA, same as every case study carries.
CTA_BLOCK = shell.CTA.format(
    cta_h='Let&#8217;s figure out what <span class="tab-em tab-butter">comes next.</span>',
    cta_p='Share what you&#8217;re trying to accomplish, what feels unclear, or where you need support.',
    cta_href='/about#contact', cta_label='Let&#8217;s talk')


OM_LABELS = ['Strategy and alignment', 'Organizational design', 'Operating model',
             'Marketing intelligence', 'Investment planning']

C2_NAV = [('outcomes', 'Outcomes'), ('context', 'The context'), ('role', 'Leadership'),
          ('model', 'The operating model'), ('changed', 'What changed')]


# Each area is written as its own block. Five identical rows was the
# problem; a loop would only have produced them again.

def bf_sections():
    a = BUILD
    out = []

    # 01 — the opener. Wide, uncontained. The 30% that used to sit here
    # is NOT repeated: it is already one of the three figures at the top
    # of the page, and Amber's note is to avoid repeating a metric
    # without new context.
    out.append(
        '        <li class="bf-open">\n'
        '          <div>\n'
        '            <p class="bf-n">01</p>\n'
        '            <h2 class="bf-h">%s</h2>\n'
        '          </div>\n'
        '          <div class="bf-copy">\n%s\n          </div>\n'
        '        </li>' % (a[0]['h'], _ps(a[0]['body'], 12)))

    # 02 — lavender block. The application still is the trigger; the
    # recording opens over the page.
    out.append(
        '        <li class="bf-block bf-lav">\n'
        '          <div class="bf-two">\n'
        '            <div>\n'
        '              <p class="bf-n">02</p>\n'
        '              <h2 class="bf-h">%s</h2>\n'
        '              <div class="bf-copy">\n%s\n              </div>\n'
        '              <p class="bf-link"><a href="/projects/business-intelligence">'
        'Read the case study on the application<span aria-hidden="true">&nbsp;&rarr;</span></a></p>\n'
        '            </div>\n'
        '            <figure class="bf-prev">\n'
        '              <a class="art-open" href="/business-intelligence-demo.mp4"\n'
        '                 data-caption="%s" data-poster="/business-intelligence-poster.webp">\n'
        '                <img src="/business-intelligence-poster.webp"\n'
        '                     alt="A screen from the marketing intelligence application."\n'
        '                     width="1280" height="720" loading="lazy" decoding="async">\n'
        '                <span class="bf-play">See the application</span>\n'
        '              </a>\n'
        '              <figcaption>%s</figcaption>\n'
        '            </figure>\n'
        '          </div>\n'
        '        </li>' % (a[1]['h'], _ps(a[1]['body'], 16), ART_CAPTION, ART_CAPTION))

    # 03 — people. Its own shape.
    out.append(
        '        <li class="bf-people">\n'
        '          <p class="bf-n">03</p>\n'
        '          <h2 class="bf-h">%s</h2>\n'
        '          <div class="bf-copy">\n%s\n          </div>\n'
        '          <ul class="bf-acts">\n%s\n          </ul>\n'
        '        </li>' % (a[2]['h'], _ps(a[2]['body'], 12), _acts()))

    # 04 — the quiet beat. No container, offset right.
    out.append(
        '        <li class="bf-quiet">\n'
        '          <p class="bf-n">04</p>\n'
        '          <h2 class="bf-h">%s</h2>\n'
        '          <div class="bf-copy">\n%s\n          </div>\n'
        '        </li>' % (a[3]['h'], _ps(a[3]['body'], 12)))

    # 05 — commercial, on sage, with the figures at display scale.
    figs = '\n'.join(
        '              <div class="bf-fig"><b>%s</b><span>%s</span><em>%s</em></div>' % row
        for row in a[4]['pair'])
    out.append(
        '        <li class="bf-block bf-sage">\n'
        '          <div class="bf-comm">\n'
        '            <div>\n'
        '              <p class="bf-n">05</p>\n'
        '              <h2 class="bf-h">%s</h2>\n'
        '              <div class="bf-copy">\n%s\n              </div>\n'
        '              <p class="bf-link"><a href="/projects/demand-generation-to-revenue">'
        'Read the case study on connecting demand generation to revenue'
        '<span aria-hidden="true">&nbsp;&rarr;</span></a></p>\n'
        '            </div>\n'
        '            <div class="bf-figs">\n%s\n            </div>\n'
        '          </div>\n'
        '        </li>' % (a[4]['h'], _ps(a[4]['body'], 16), figs))

    return '\n'.join(out)


def _ps(paras, indent):
    pad = ' ' * indent
    return '\n'.join('%s<p>%s</p>' % (pad, p) for p in paras)


def _acts():
    """What the people work consisted of.

    EVERY LINE HERE IS FROM THE RESUME: "Rebuilt the marketing function,
    designing roles and developing talent within existing budget
    parameters", plus Organizational Design and Talent Development in
    core expertise. There are no named programs, headcounts or outcomes
    because nothing in any source gives them, and the brief says not to
    fabricate. This is the one place on the page where real examples
    would add the most and where I have the least.
    """
    rows = [('Roles drawn for the next stage',
             'Not for the work in front of the team, which is the easier and more expensive habit.'),
            ('Talent developed in place',
             'Which of the roles existed, which could be grown into, and which had to be brought in.'),
            ('Inside the budget that existed',
             'The function was rebuilt without a case for a bigger one.')]
    return '\n'.join(
        '            <li><strong>%s</strong><span>%s</span></li>' % r for r in rows)




def direction_c2():
    slabs = '\n'.join(
        '        <div class="ec-slab"><span class="ec-n">%s</span><span class="ec-w">%s</span>'
        '<span class="ec-when">%s</span></div>' % r for r in RESULTS[1:])
    lead = RESULTS[0]
    pmeta = '\n'.join('            <div><dt>%s</dt><dd>%s</dd></div>' % kv for kv in HERO_META)
    nav = '\n'.join('          <li><a href="#%s">%s</a></li>' % n for n in C2_NAV)
    build = bf_sections()
    # Paired rows, so the left and the right of each line sit on one
    # grid row and cannot drift apart when a line wraps.
    barows = '\n'.join('        <div class="ec-was">%s</div>\n'
                       '        <div class="ec-now">%s</div>' % r for r in BA)
    spine = '\n'.join('          <li><span class="ec-sp-when">%s</span><span class="ec-sp-t">%s</span>'
                      '<p>%s</p></li>' % r for r in LADDER)
    role = '\n'.join('          <p>%s</p>' % p for p in ROLE_BODY)
    insight = '\n'.join('          <p>%s</p>' % p for p in INSIGHT_BODY)
    rel = shell_related()
    cta = CTA_BLOCK

    body = '''
  <header class="ec-hero">
    <div class="ec-wrap">
      <a class="ec-back" href="/projects">&#8592;&nbsp; All case studies</a>
      <div class="ec-hero-grid">
        <div>
          <p class="ec-eyebrow">%(eyebrow)s</p>
          <h1 class="ec-h1">%(h1)s</h1>
          <p class="ec-role"><strong>%(role_title)s</strong><span>Senior in-house marketing leadership</span></p>
          <p class="ec-deck">%(deck)s</p>
        </div>
        <div class="ec-proof">
          <span class="ec-proof-n">%(ln)s</span>
          <span class="ec-proof-w">%(lw)s</span>
          <span class="ec-proof-when">%(lwhen)s</span>
          <dl class="ec-pmeta">
%(pmeta)s
          </dl>
        </div>
      </div>
    </div>
  </header>

  <nav class="cst-nav" aria-label="Sections of this case study">
    <div class="wrap">
      <ul>
%(nav)s
      </ul>
    </div>
  </nav>

  <div class="ec-wrap">

    <section id="outcomes" style="padding-top:clamp(30px,3.4vw,48px)" aria-labelledby="ec-r">
      <h2 id="ec-r" class="visually-hidden">Selected outcomes</h2>
      <div class="ec-slabs">
%(slabs)s
      </div>
      <p class="ec-note">%(note)s</p>
    </section>

    <section class="ec-sec" id="context">
      <div class="ec-split">
        <div>
          <p class="ec-kicker">The context</p>
          <h2 class="ec-h2">%(insight)s</h2>
        </div>
        <div class="ec-read">
%(insight_body)s
        </div>
      </div>
    </section>

  </div>

  <div class="ec-band">
   <div class="ec-wrap">
    <section class="ec-sec" id="role">
      <p class="ec-kicker">Leadership</p>
      <h2 class="ec-h2">Evolving the marketing function</h2>
      <div class="ec-lead">
        <div class="ec-read">
%(role)s
        </div>
        <ol class="ec-spine">
%(spine)s
        </ol>
      </div>
    </section>

   </div>
  </div>

  <div class="ec-wrap">

    <section class="ec-sec" id="model">
      <p class="ec-kicker">What I built</p>
      <h2 class="ec-h2">Building the function</h2>
      <ol class="bf">
%(build)s
      </ol>
    </section>

  </div>

  <div class="ec-band">
   <div class="ec-wrap">
    <section class="ec-sec" id="changed">
      <div class="ec-split">
        <div>
          <p class="ec-kicker">What changed</p>
          <h2 class="ec-h2">The starting point, and the capabilities established</h2>
        </div>
        <div class="ec-read">
          <p>%(extra)s</p>
          <div class="ec-pull"><p>&#8220;%(close)s&#8221;</p></div>
        </div>
      </div>
      <div class="ec-ba">
        <p class="ec-col-h ec-was">The starting point</p>
        <p class="ec-col-h ec-now">The capabilities established</p>
%(barows)s
      </div>
    </section>
   </div>
  </div>

%(rel)s
%(cta)s
''' % dict(eyebrow=EYEBROW, h1=H1, deck=DECK, role_title=HERO_ROLE, pmeta=pmeta, nav=nav,
           ln=lead[0], lw=lead[1], lwhen=lead[2], slabs=slabs, note=RESULTS_NOTE,
           insight=INSIGHT, insight_body=insight, role=role, spine=spine, build=build,
           extra=EXTRA, close=CLOSE, barows=barows, rel=rel, cta=cta)
    page('concept-c2', 'Concept C, second iteration',
         'Concept C &middot; iteration 2', C2_CSS, body)




# ================================================== "Building the function"
# Amber, 2026-12-10: "Reconsider the operating model section entirely. I am
# not convinced that the current graphic adds meaningful value. The
# combination of competency tags, five supporting workstreams and
# subsequent detailed workstream descriptions creates unnecessary
# repetition... The section should demonstrate what I built, led and
# established rather than explain a theoretical marketing operating model."
#
# The diagram is gone and so are the three passes at the same list. Five
# areas, each stated once, in her own framing.
#
# EVIDENCE APPEARS ONLY WHERE IT EXISTS. One real asset applies to this
# engagement: the marketing intelligence application, which is hers and
# already carries its own mock-up disclosure on /projects/business-
# intelligence. Two more areas carry approved figures. Two carry nothing,
# and are text, because the brief says do not fabricate work samples or
# introduce generic graphics to fill space. That asymmetry is the
# alternating rhythm rather than a gap in it.

BUILD = [
    dict(
        n='01', h='Business strategy and investment planning',
        body=['<strong>Start from the business plan, not the marketing plan.</strong> The first question '
              'was where the company intended to be, and what it would need from marketing to get there. '
              'The marketing plan came second, and it was shorter for it.',
              'I direct the annual marketing budget, including resource allocation, forecasting and '
              'scenario-based financial planning. The budget is argued in the same language as every '
              'other commercial case, which matters more than it sounds: <strong>marketing budgets get '
              'cut when nobody outside marketing can explain them.</strong>'],
        # No stat. 30% is already one of the three figures at the top of
        # the page, and a metric does not repeat without new context.
    ),
    dict(
        n='02', h='Marketing intelligence and application development',
        body=['One place to read performance, with the age of every figure visible, so a quarter can be '
              'set against the same quarter two years back.',
              'I started from the decisions rather than from the data, then <strong>designed and built the '
              'application myself, a feature at a time.</strong> It supports historical benchmarking, '
              'attribution analysis and investment decisions.'],
        art=True,
        link=('/projects/business-intelligence', 'Read the case study on the application'),
    ),
    dict(
        n='03', h='Organizational design and people development',
        body=['I drew the roles the function would need at the next stage, then worked out which of them '
              'existed, which could be grown into, and which had to be brought in. <strong>It is tempting '
              'to hire for the work in front of you instead.</strong>',
              'The function was rebuilt that way, designing the roles and developing the talent inside the '
              'budget that already existed rather than against a case for a bigger one.'],
    ),
    dict(
        n='04', h='Marketing operations and infrastructure',
        body=['How the work actually moves: who decides, what gets written down, and what the team can '
              'hand on without a meeting.',
              '<strong>A function that only runs when a particular person is in the room has a ceiling.</strong> '
              'The operating model is what takes that ceiling off, and it is the piece a team has to help '
              'shape or it does not survive contact with a busy quarter.'],
    ),
    dict(
        n='05', h='Commercial strategy and execution',
        body=['Full-funnel demand generation, brand positioning, product launches, website strategy and the '
              'CRM work underneath all of it.',
              'With Sales, <strong>targeted account-based campaigns and outbound sequences</strong>, aimed at '
              'new customer acquisition and at cross-sell and upsell into the existing base. Those three '
              'motions start from different places and close on different timelines, and running them as one '
              'program is how marketing reports a healthy number Sales does not recognize.'],
        pair=[('80%', 'of new customers sourced by marketing', '2026 to date'),
              ('80% / 50%', 'more paid search conversions, at half the cost per conversion', '')],
        link=('/projects/demand-generation-to-revenue', 'Read the case study on connecting demand generation to revenue'),
    ),
]

ART_CAPTION = ('An illustrative mock-up of the marketing intelligence application. The company, the '
               'screens and the figures in it are invented, and no part of it reproduces the original, '
               'which was built inside an employer and is owned by them.')


def main():
    direction_a()
    direction_b()
    direction_c()
    direction_c2()


if __name__ == '__main__':
    main()