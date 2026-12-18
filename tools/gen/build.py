#!/usr/bin/env python3
"""Generate the ten standalone case study pages.

Run from anywhere:  python3 -I build.py
Writes /home/user/AF-Website/work-<slug>.html

Nothing in here invents content. Every sentence is either copy that was
already published on /projects, or copy written for the two anonymized
case studies from positioning Amber has already approved elsewhere on the
site. Where a verified figure is missing the page carries a visible
{{...}} marker, per CLAUDE.md.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shell import HEAD, CTA, blocks, anonymize  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = ROOT


# ---------- block helpers -------------------------------------------------

def ba(was_head, now_head, rows):
    """The before/after comparison, the same component the flagship uses."""
    lis = '\n'.join(
        '            <li>\n'
        '              <span class="cst-was"><span>%s</span></span>\n'
        '              <span class="cst-now"><span>%s</span></span>\n'
        '            </li>' % (w, n) for w, n in rows)
    return ('        <div class="cst-ba">\n'
            '          <div class="cst-ba-head" aria-hidden="true">\n'
            '            <span>%s</span>\n            <span>%s</span>\n'
            '          </div>\n'
            '          <ul class="cst-ba-rows">\n%s\n          </ul>\n'
            '        </div>' % (was_head, now_head, lis))


def path(stages):
    """A development pathway: labelled stages on one line.

    Deliberately not boxes and arrows. It is the same family as the
    flagship's mandate rail: stages on a shared rule, read left to
    right, stacked on a phone. It shows a route that existed, not a
    sequence every person completed, so the copy beside it does the
    qualifying and the graphic stays quiet. (2026-12-11)
    """
    lis = '\n'.join(
        '            <li><span class="cst-path-n" aria-hidden="true"></span>'
        '<span class="cst-path-t">%s</span></li>' % s for s in stages)
    return ('        <ol class="cst-path" aria-label="How the opportunities '
            'built on each other">\n%s\n        </ol>' % lis)


def attrib(text):
    """A quiet attribution line at the foot of the body.

    Not a section: it takes no heading, no rail entry and no reveal, so
    it reads as a footnote to the page rather than as a disclaimer with
    its own billing. Added for MembersFirst (2026-12-11) to state who
    did what in an engagement that runs through an agency.
    """
    return '      <p class="cst-attrib">%s</p>' % text


def slug(text):
    """An id for a section, from its heading."""
    t = re.sub(r'<[^>]+>', '', text)
    t = t.replace('&#8217;', '').replace('&amp;', 'and')
    t = re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')
    return '-'.join(t.split('-')[:4]) or 'section'


def sec(h2, *paras, cls='', nav=None):
    """A body section.

    `nav` is the label this section gets in the sticky rail, defaulting
    to the heading. Several headings are full sentences and would wrap
    to four lines in a 208px rail, so those pass a short one.
    """
    c = ' ' + cls if cls else ''
    body = '\n'.join('        <p>%s</p>' % p for p in paras)
    sid = slug(h2)
    return ('      <section class="cst-sec reveal%s" id="%s" data-nav="%s">\n'
            '        <h2>%s</h2>\n%s\n      </section>'
            % (c, sid, nav or h2, h2, body))


def calls(h2, items, nav=None):
    lis = '\n'.join(
        '          <li><strong>%s</strong><span>%s</span></li>' % (t, b) for t, b in items)
    sid = slug(h2)
    return ('      <section class="cst-sec reveal" id="%s" data-nav="%s">\n'
            '        <h2>%s</h2>\n'
            '        <ol class="cst-calls">\n%s\n        </ol>\n'
            '      </section>' % (sid, nav or h2, h2, lis))


# A rail with one or two entries is not orientation, it is decoration:
# a2-exteriors is a single section and would get a rail listing the page
# it is already on. Three is the floor. (CLAUDE.md: pages carry only the
# blocks their content fills; they are meant to differ.)
RAIL_MIN = 3


def build_rail(blocks_html, cta_href='/about#contact'):
    """The sticky section rail, or '' when there is too little to navigate."""
    found = re.findall(r'<section class="cst-sec[^"]*" id="([^"]+)" data-nav="([^"]*)"',
                       blocks_html)
    if len(found) < RAIL_MIN:
        return ''
    items = '\n'.join(
        '            <li><a href="#%s">%s</a></li>' % (sid, nav) for sid, nav in found)
    return ('''      <aside class="cst-rail">
        <nav class="cst-nav" aria-label="Sections of this case study">
          <p class="cst-rail-label" id="rail-label">In this case study</p>
          <ul aria-labelledby="rail-label">
%s
          </ul>
        </nav>
        <div class="cst-rail-cta">
          <p class="cst-rail-q">Working on something like this?</p>
          <a class="arrow-link" href="%s">Start a conversation</a>
        </div>
      </aside>
''' % (items, cta_href))


def metrics(h2, rows, note):
    lis = []
    for fig, what, when in rows:
        when_s = '<span class="cm-when">%s</span>' % when if when else ''
        lis.append('            <li><span class="cm-fig">%s</span>'
                   '<span class="cm-what">%s</span>%s</li>' % (fig, what, when_s))
    return ('      <section class="cst-sec reveal">\n'
            '        <h2>%s</h2>\n'
            '        <ul class="case-metrics">\n%s\n        </ul>\n'
            '        <p class="cm-note">%s</p>\n'
            '      </section>' % (h2, '\n'.join(lis), note))


def quote(text, mono, name, role, tint='q-lavender'):
    return ('      <figure class="quote-card reveal %s">\n'
            '        <blockquote>%s</blockquote>\n'
            '        <figcaption class="quote-foot">\n'
            '          <span class="monogram" aria-hidden="true">%s</span>\n'
            '          <span><span class="who-name">%s</span><br>'
            '<span class="who-role">%s</span></span>\n'
            '        </figcaption>\n'
            '      </figure>' % (tint, text, mono, name, role))


# RETIRED 2026-12-10. The text link under a thumbnail was missed; Amber
# wanted one button instead. Use artbutton(). Kept only so the shape of
# what it produced is on the record.
def artlink(label, href, caption, more=''):
    more_a = ' data-more="%s"' % more if more else ''
    return ('      <p class="art-link reveal"><a class="art-open" href="%s" '
            'data-caption="%s"%s>%s</a></p>' % (href, caption, more_a, label))


# The evidence CTA. One button, labelled for what the thing IS, opening
# the lightbox. href is a real asset so a click works with JS off; a
# poster means main.js treats it as a recording. count fills the pill,
# and only when there is more than one piece.
def artbutton(label, href, caption, more='', count=1, poster=''):
    more_a = ' data-more="%s"' % more if more else ''
    more_a += ' data-poster="%s"' % poster if poster else ''
    n = ' <span class="art-cta-n">%d</span>' % count if count > 1 else ''
    return ('      <p class="art-cta reveal"><a class="btn btn-outline art-open" href="%s" '
            'data-caption="%s"%s>%s%s</a></p>' % (href, caption, more_a, label, n))


# RETIRED 2026-12-10, with video() below it. Nothing is shown inline on
# a case study any more; the work opens from an artbutton(). These two
# are still correct for a figure that genuinely has to be read on the
# page rather than opened, which no case currently has.
def image(src, alt, w, h, caption, cls=''):
    c = ' ' + cls if cls else ''
    return ('      <figure class="cst-figure reveal%s">\n' % c +
            '        <img src="%s" alt="%s" width="%s" height="%s" loading="lazy" decoding="async">\n'
            '        <figcaption>%s</figcaption>\n'
            '      </figure>') % (src, alt, w, h, caption)


def video(poster, src, alt, disclosure):
    return ('      <figure class="cst-figure reveal">\n'
            '        <video controls preload="none" width="1280" height="720" poster="%s">\n'
            '          <source src="%s" type="video/mp4">\n'
            '          %s\n'
            '        </video>\n'
            '        <p class="cst-disclosure">%s</p>\n'
            '      </figure>' % (poster, src, alt, disclosure))


# The closing beat in her own voice. It used to be an eyebrow label over
# bare prose, which read as a footnote. Amber, 2026-12-10: "this should
# be the quote block we've been using, remove a note header." So it is
# the .quote-card, with no label and no attribution foot: there is
# nobody to attribute it to on her own case study.
def reflect(text):
    return ('      <figure class="quote-card cst-reflect reveal q-lavender">\n'
            '        <blockquote>%s</blockquote>\n'
            '      </figure>' % text)


def anon(note):
    return '      <p class="cst-anon reveal">%s</p>' % note


# One line, in her voice. The long version was four lines of disclaimer
# in the hero, answering an objection before the reader had raised it.
ANON_NOTE = (
    'I&#8217;ve left out the organization, its market, its timeline and its numbers. What is here is the decisions.')


# ---------- the cases -----------------------------------------------------

LEAD_CAT = 'Leadership &amp; Growth'
CLIENT_CAT = 'Consulting &amp; Client Work'
SYS_CAT = 'Systems, Technology &amp; AI'

CTA_HIRE = dict(
    cta_h='Let&#8217;s figure out what <span class="tab-em tab-butter">comes next.</span>',
    cta_p='Share what you&#8217;re trying to accomplish, what feels unclear, or where you need support.',
    cta_href='/about#contact', cta_label='Let&#8217;s talk')

CTA_CONSULT = dict(
    cta_h='Working on something <span class="tab-em tab-butter">like this?</span>',
    cta_p='Tell me where the business is heading and what is getting in the way. We can work out whether this is the kind of help you need.',
    cta_href='/about#contact', cta_label='Start a conversation')

CASES = []

# ---- 1. REMOVED. marketing-function-next-stage is now hand-built in
#        flagship.py on the new design system. Regenerating it from
#        this template would overwrite that page with the old one.

# ---- 2. Connecting demand generation to revenue --------------------------
CASES.append(dict(
    slug='demand-generation-to-revenue',
    crumb='Connecting demand generation to revenue',
    title='Connecting Demand Generation to Revenue | Amber Fugedi',
    desc='How I connect B2B demand generation, pipeline performance and marketing investment to the revenue the business is actually carrying, working alongside Sales rather than beside it.',
    eyebrow=LEAD_CAT,
    h1='Connecting demand generation to revenue',
    intro='Marketing can hit every number it sets for itself and still not be trusted by the people carrying the revenue target. This case study is about closing that gap: working with Sales toward one commercial outcome rather than two parallel ones.',
    anon=ANON_NOTE,
    meta=[('Context', 'Senior in-house marketing leadership'),
          ('Role', 'Owner of demand generation and marketing investment'),
          ('Focus', 'Demand generation, Sales partnership, pipeline performance, investment planning')],
    # The page about demand generation carried no figures, while two
    # approved ones about demand generation sat only on the flagship.
    # This page names no employer, so the rule the figures travel under
    # -- never beside a named company -- still holds. Wording is the
    # flagship's, unchanged.
    # The revenue figures belong on the revenue page (Amber, 2026-12-11:
    # "i'm not sure this is the right stats to showcase"). 421% and 2.6x
    # are demand generation turning into revenue, which is this page's
    # whole argument; they had been sitting on the flagship, which is
    # about org design and investment planning. The paid search pair
    # moved the other way: it is channel efficiency, not a revenue
    # connection, and it left two different 80% figures in one strip.
    # No figure now appears on both case studies.
    band=([('421%', 'year-over-year growth in marketing-sourced new customer bookings',
            'through October 15, 2026, against the equivalent 2025 period'),
           ('2.6x', 'median marketing-sourced new customer booking value', '2025 to 2026'),
           ('80%', 'of new customers sourced by marketing', '2026 to date')],
          'The results came from the whole team and the wider business working toward the '
          'same targets.'),
    blocks=[
        sec('The business context',
            'Marketing and sales usually measure different things. Marketing counts what it generates. Sales counts what it closes. Both sets of numbers are accurate, and neither one answers the question the business actually has, which is whether the money going into demand generation is turning into revenue.',
            'The gap is structural rather than anyone&#8217;s fault: it is what you get when two functions are measured on their own outputs. It is also expensive, because it turns every investment conversation into an argument about whose numbers are real. Closing it is what this work is for.'),
        sec('What I owned',
            'Demand generation end to end, the marketing investment behind it, and the enablement work that sits between the two functions. The job was to make marketing answerable for commercial outcomes rather than for marketing outcomes, and then to build the demand programs that could actually carry that.',
            'In practice that is full-funnel demand generation, brand positioning, product launches, website strategy and the CRM work underneath all of it. <strong>The programs and the plumbing are the same job.</strong> A campaign that cannot be attributed is an argument you lose later.'),
        sec('Where the partnership gets specific',
            'The clearest version of working with Sales rather than beside them is building the programs together. I develop <strong>targeted account-based campaigns and outbound sequences with Sales</strong>, aimed at new customer acquisition and at cross-sell and upsell into the existing base.',
            'Those three motions are usually treated as one pipeline and they are not. A new logo, an expansion and a cross-sell start from different places, need different proof and close on different timelines. Running them as one program is how marketing ends up reporting a healthy number that Sales does not recognize.', nav='In practice'),
        sec('Working with Sales',
            'This is the part that does the most work, and the part that is hardest to shortcut. I work closely with Sales and the other business leaders to connect demand generation, pipeline performance and marketing investment to shared commercial goals. In practice that means a few things.',
            'It means agreeing what counts before the quarter starts rather than arguing about it afterwards, so a lead, an opportunity and a sourced deal mean the same thing on both sides of the house. It means marketing looking at the same pipeline Sales looks at, in the same view, so a disagreement about performance is a disagreement about one set of figures instead of two. It means marketing being present for the conversations about what is actually closing and why, because the reasons deals stall are the best demand generation brief there is. And it means marketing carrying part of the commercial number, not a separate one that can be hit in a quarter the business misses.',
            'What it does not mean is paperwork between the two teams. The useful version of this is a shared view and a shared goal, not a contract.'),
        calls('The decisions that mattered', [
            ('Measure marketing on sourced revenue, not on volume.',
             'Lead counts reward the cheapest lead. Sourced bookings reward the right one. Changing what marketing is judged on changes what marketing builds long before any campaign does.'),
            ('Agree the definitions once, in public.',
             'Most of the friction between marketing and sales is two teams using the same five words to mean different things.'),
            ('Follow the money through the whole path, not to the handoff.',
             'A program that produces a lot of pipeline and very little revenue is a program that is working perfectly and should be stopped.'),
            ('Spend where the evidence points, including away from marketing&#8217;s own favorites.',
             'The investment analysis is only credible if it is allowed to recommend cutting something marketing likes.'),
        ], nav='Key decisions'),
        sec('What it builds',
            'When this works, the arguments change. Sales stops asking marketing for more leads and starts asking for a specific kind of conversation. Marketing stops defending its volume and starts defending its allocation. The investment case for next year is built on what the business already learned this year, in numbers both functions recognize.',
            'The quieter outcome is that marketing stops having to justify itself every quarter. When the number it reports is a number the business already uses, the conversation moves on to what to do next.'),
        reflect('The marketing was never the hard part. The hard part was getting two functions to agree on what good looks like, and then being willing to be measured against it. I would rather own a smaller number that the business believes than a larger one it argues with.'),
    ],
    related=[('/projects/marketing-function-next-stage', 'Leadership &amp; growth',
              'Building a marketing function for its next stage of growth',
              'The organizational half of the same job: roles, operating model and the intelligence behind them.'),
             ('/projects/business-intelligence', 'Systems, technology &amp; AI',
              'Building the reporting the business plans from',
              'The measurement that makes a commercial argument possible in the first place.')],
    cta=CTA_HIRE,
))

# ---- 4. Scan-Optics ------------------------------------------------------
# Source: Amber's resume, supplied 2026-12-10. The dollar pair behind the
# 115% ($1.3M to $2.8M) is on the resume and does NOT go on the site:
# percentages publish, dollar amounts do not, for every client.
CASES.append(dict(
    slug='scan-optics',
    crumb='Scan-Optics',
    title='Scan-Optics | Rebuilding Demand Generation Around a New Direction',
    desc='Marketing Director at Scan-Optics: rebuilding demand generation, CRM, ABM, paid media, events and an outbound BDR motion around a repositioning toward intelligent automation, with opportunity creation up 115%.',
    eyebrow=LEAD_CAT,
    h1='Rebuilding demand generation around a new direction',
    intro='Scan-Optics was repositioning a decades-old document technology business toward intelligent automation. The marketing function was established and working. The opportunity was to bring it in line with where the company was going.',
    meta=[('Organization', 'Scan-Optics'),
          ('Industry', 'Document technology and digital transformation'),
          ('Role', 'Marketing Director, 2021&#8211;2023'),
          ('Scope', 'Demand generation strategy, marketing infrastructure, outbound, partner marketing, performance reporting to leadership')],
    band=([('115%', 'more opportunity creation', ''),
           ('47%', 'more inbound leads', '')],
          'Measured over 2021&#8211;2023.'),
    blocks=[
        sec('The business context',
            'A decades-old business in document technology was repositioning toward intelligent automation. <strong>That is a harder marketing problem than it sounds, because nothing was broken.</strong> The function was established, the programs were running and the numbers were not alarming. They were just pointed at the company Scan-Optics had been rather than the one it was becoming.',
            'A repositioning of that kind does not fail loudly. It fails by continuing to work, slightly, for an audience the business is walking away from, while the audience it is walking toward never hears from it. The job was to move the whole function across before the gap showed up in the pipeline.'),
        sec('How I read the situation',
            'A repositioning changes who you are selling to before it changes anything else, so that is where the work started rather than with campaigns. I defined the <strong>total addressable market, the ideal customer profiles and the market segmentation</strong> for intelligent automation, and everything downstream was built against those rather than against the audience the existing programs had been written for.',
            'That ordering mattered. Rebuilding campaigns first would have produced better-looking versions of work aimed at the wrong companies, and it would have taken a year to find out.', nav='Reading it'),
        calls('The strategy, and what each part was for', [
            ('Targeting and segmentation',
             'The addressable market, the ideal customer profiles and the segmentation underneath them. This set who every program after it was aimed at, and it is the decision the rest of the work depends on.'),
            ('Marketing infrastructure and CRM',
             'I implemented HubSpot CRM and the marketing infrastructure around it, to improve lead management, attribution and campaign visibility. Before you can argue for a budget you have to be able to say what the last one did.'),
            ('Demand generation',
             'Account-based marketing, paid media, event marketing and outbound, rebuilt around the new positioning rather than adapted from the old one. Opportunity creation is what these were judged on.'),
            ('Inbound and nurture',
             'SEO, paid advertising and automated nurture campaigns, which is where the 47% inbound growth came from. Different buyers arrive by different routes and the two halves were run as one plan.'),
            ('Partner marketing',
             'Campaigns run with Dropbox, UKG and Xerox, reaching buyers already inside a technology decision rather than trying to start one.'),
        ], nav='The strategy'),
        sec('Working with Sales',
            'I <strong>managed an outsourced BDR team</strong> and owned the outbound strategy, the messaging and the qualification criteria they worked to. An outsourced team is unforgiving in a useful way: it will do exactly what the brief says, so a vague ICP or a loose definition of a qualified prospect shows up as wasted calls within a fortnight rather than at the end of a quarter.',
            'That is also why the targeting work came first. The BDR motion was the fastest test of whether the new ideal customer profile was real, and refining the messaging against what those conversations actually hit was quicker than waiting for a campaign to tell me.'),
        sec('Reporting, and what it was for',
            'I <strong>reported campaign ROI, pipeline performance and budget allocation to leadership</strong>, where it fed revenue planning and board decisions. This is the part of the job that gets described as reporting and is really about argument.',
            'A repositioning asks a company to spend against a market it has not sold into yet. The case for continuing has to be made in numbers the rest of the business already uses, and it has to be made before the lagging indicators arrive. Attribution and campaign visibility existed so that conversation could happen on evidence rather than on conviction.', nav='Reporting'),
        sec('What changed',
            'Opportunity creation grew 115% and inbound leads 47% across 2021 to 2023.',
            'The repositioning, the infrastructure and the programs all landed in that window, so the figures belong to the whole of it. I would not claim the targeting work alone produced them. <strong>The honest version is that the programs had a clearer audience to aim at, the business had a clearer thing to sell, and the reporting made it possible to keep funding both while the market caught up.</strong>'),
    ],
    related=[('/projects/stormwaterone', 'Leadership &amp; growth',
              'StormwaterONE',
              'The same demand generation question under a budget that had to come down rather than go up.'),
             ('/projects/demand-generation-to-revenue', 'Leadership &amp; growth',
              'Connecting demand generation to revenue',
              'Where the work with Sales goes next: shared definitions and one commercial number.')],
    cta=CTA_HIRE,
))

# ---- 5. StormwaterONE ----------------------------------------------------
# Source: Amber's resume, supplied 2026-12-10. The strategic-partner-to-
# the-President line and the team building are from it; neither was
# anywhere on the site before.
CASES.append(dict(
    slug='stormwaterone',
    crumb='StormwaterONE',
    title='StormwaterONE | More Qualified Leads on a Smaller Paid Budget',
    desc='Marketing Director at StormwaterONE: growing qualified leads 95% while cutting paid media spend 36%, by moving acquisition toward webinars, building nurture automation and migrating the MarTech stack.',
    eyebrow=LEAD_CAT,
    h1='More qualified leads on a smaller paid budget',
    intro='A niche eLearning company with an opportunity to bring brand and demand generation into one direction, and to get more out of its paid media investment.',
    meta=[('Organization', 'StormwaterONE'),
          ('Industry', 'eLearning, environmental certification'),
          ('Role', 'Marketing Director, 2019&#8211;2021'),
          ('Scope', 'Acquisition strategy, nurture and personalization, webinars, MarTech migration, team building')],
    band=([('95%', 'more qualified leads', ''),
           ('~36%', 'less paid media spend', ''),
           ('35%', 'higher impression share', '')],
          'Measured over 2019&#8211;2021.'),
    blocks=[
        sec('The business context',
            'A niche eLearning company selling stormwater certification, in a market small enough that paid media reaches the same people repeatedly. <strong>In a small market, more spend does not buy more audience. It buys the same audience more often.</strong>',
            'Brand development and demand generation were pulling in slightly different directions, and the paid budget was carrying more of the acquisition load than it should have been. The work was to align brand, demand generation, technology and the team behind one direction, against revenue growth and market expansion.'),
        sec('How I read the situation',
            'Spending less on paid media only works if something else picks up the volume, so the question was never how to cut the budget. It was which channel could do the work more cheaply and keep doing it.',
            '<strong>For a company whose product is education, the answer was the thing it was already good at.</strong> Teaching the subject and selling the course are the same motion, which meant the cheaper channel was not a new capability to buy. It was one to run properly.', nav='Reading it'),
        calls('What I built', [
            ('Webinars as an acquisition channel',
             'Developed into a leading lead source, with more registrants going on to become paying students. This is the piece that made the paid reduction survivable.'),
            ('Nurture and personalization',
             'Automated nurture built around where someone sat in the certification cycle, so the leads paid media did generate were worked properly rather than once.'),
            ('Paid media, reduced and retargeted',
             'Less spend against a tighter audience, which raised impression share 35% against the accounts that mattered while the total came down 36%.'),
            ('A MarTech migration',
             'Moved the stack without breaking business continuity, which is the part nobody notices when it goes well and everybody notices when it does not.'),
        ]),
        sec('Working with the business',
            'I served as a <strong>strategic partner to the President</strong>, which in a company that size means marketing is in the room for decisions that are not marketing decisions. I contributed to process improvement, talent strategy and technology adoption.',
            'That is the part of this engagement I would point an executive hiring manager at. The lead growth came from channel work that any good marketer could run. Being the person the President worked through on process, hiring and technology is a different job, and it is the one that made the channel work possible: the MarTech migration and the webinar program both needed decisions outside marketing to go a certain way.', nav='With the business'),
        sec('Building the team',
            'I <strong>recruited and mentored over half of the marketing team</strong> and established an internship program to strengthen the talent pipeline.',
            'A small company cannot hire its way to a marketing function, and it cannot keep buying the capability either. The internship program was the cheaper answer to both, and it is why the work outlasted any single campaign.'),
        sec('What changed',
            'Qualified leads grew 95% on roughly 36% less paid media spend, with impression share up 35%, across 2019 to 2021.',
            '<strong>The efficiency came from moving acquisition toward a channel the company could run itself, not from buying better.</strong> That is worth saying plainly, because a paid-media saving that depends on an owned channel only holds while that channel keeps working, and keeping it working is a staffing question as much as a marketing one. That is what the team building was for.'),
        quote('&#8220;She has directly impacted the company&#8217;s sales and profit margin.&#8221;',
              'AP', 'Alisa P.', 'Instructional Designer, StormwaterONE', tint='q-sage'),
    ],
    related=[('/projects/scan-optics', 'Leadership &amp; growth',
              'Scan-Optics',
              'Demand generation rebuilt around a repositioning, with an outbound team and a CRM behind it.'),
             ('/projects/marketing-function-next-stage', 'Leadership &amp; growth',
              'Building a marketing function for its next stage of growth',
              'Building the function itself, rather than the channels inside one.')],
    cta=CTA_HIRE,
))

# ---- 6. MembersFirst -----------------------------------------------------
CASES.append(dict(
    slug='membersfirst-credit-union',
    crumb='MembersFirst CT Federal Credit Union',
    title='MembersFirst CT Federal Credit Union | From In-House Marketer to Long-Term Strategic Partner',
    desc='Strategic marketing leadership for a community credit union: lending and member acquisition, marketing prioritization, agency coordination, performance analysis and member communications. First an in-house role, now an ongoing external partnership.',
    eyebrow=CLIENT_CAT,
    h1='From in-house marketer to long-term strategic partner',
    intro='What began as an in-house marketing role evolved into an ongoing partnership. Today I lead marketing strategy for MembersFirst, aligning business priorities, agency execution and member communications.',
    meta=[('Client', 'MembersFirst CT Federal Credit Union'),
          ('Industry', 'Financial services'),
          ('Engagement', 'Ongoing strategic marketing partnership'),
          ('Focus', 'Strategy, acquisition, agency coordination and member communications')],
    blocks=[
        sec('Balancing acquisition and member experience',
            'MembersFirst is a community credit union serving Connecticut members. Its marketing has to support several objectives at once: attracting new members, generating interest in lending products, communicating financial services and keeping existing members informed.',
            'A HELOC campaign needs a different approach from an auto loan promotion. Member communications have a different purpose from acquisition advertising. And each competes for attention and resources.',
            'The challenge is making sure those efforts connect to the credit union’s broader priorities rather than operating as separate marketing activities.', nav='The business'),
        sec('Leading the strategy. Partnering on execution.',
            'My role is to help determine where marketing should focus, and to work with an external agency to translate those priorities into campaigns and programs.',
            'That includes connecting lending and membership objectives to acquisition strategy, reviewing marketing performance, shaping content priorities and identifying opportunities to improve how the work gets done.',
            'The agency brings specialized execution capabilities across digital channels. I provide strategic direction and continuity, while also contributing directly to selected communications and operational projects.',
            'It is a collaborative arrangement that lets the credit union draw on different capabilities without every marketing function needing to exist internally.', nav='Strategy and agency'),
        calls('Where the work comes together', [
            ('Lending and member acquisition',
             'Marketing supports several financial products, including home equity lines of credit, auto loans, personal loans and mortgages, alongside new membership acquisition. My focus is the strategy across these priorities, helping direct marketing efforts and using available reporting to evaluate where attention and investment should go.'),
            ('Agency partnership and campaign direction',
             'Working with an agency means strategy and execution have to stay connected. I provide marketing direction while collaborating with the agency on campaigns and digital acquisition. The goal is to keep the work aligned with the credit union’s objectives, not simply to launch more campaigns.'),
            ('Content and member communications',
             'Alongside acquisition, the credit union needs consistent communication with existing members. My involvement includes content planning, newsletters, product promotions and member-facing communications. This work requires attention to accuracy, clarity and the additional review considerations that come with financial services.'),
            ('Performance and decision-making',
             'The marketing program tracks activity across advertising, website acquisition, lending applications and signed loans. I use that information to inform strategy and evaluate priorities. The important distinction is between generating marketing activity and understanding how that activity relates to business outcomes.'),
            ('Building practical tools',
             'I have also developed a MembersFirst Content Engine to support aspects of content planning and production. It is an example of how my role can move between leadership and implementation when a practical tool can make the work more manageable. '
             '<a href="/projects#builds">Explore the Content Engine project</a>.'),
        ], nav='The work'),
        # Section 4 of the brief: explain what the search work represents,
        # without claiming she optimized every page, that every planned
        # recommendation shipped, or any outcome. The ranking figures are
        # held back until the workbook arrives and the credit union
        # approves them, so this section carries the strategy only.
        sec('Search visibility for lending products',
            'A lot of lending demand starts in search. Someone comparing home equity rates or looking at auto loans is usually searching well before they are ready to apply, and a credit union competing against banks with far more to spend cannot buy its way to the top of every one of those results.',
            'So search gets planned rather than left to run. I set the priorities: which lending products need visibility, which pages should be answering those searches, and where local search matters, because a community credit union competes in specific towns rather than nationally. The agency carries the specialist execution against that plan.',
            'Then we review how it performed and adjust. Not every recommendation in a search plan survives a release schedule and a compliance review, and the useful question at each review is which priorities still hold and which pages are worth the next round of attention.',
            nav='Search visibility'),
        sec('What this partnership demonstrates',
            'The most meaningful part of this engagement is its continuity. What began as an in-house marketing role evolved into a long-term external partnership that continues to support acquisition, member communications, planning and execution.',
            'The structure has changed, but the need for someone who understands the business and can connect marketing decisions across different priorities has remained.',
            'I do not need to personally execute every campaign to lead the marketing. But I do need to understand the work, the people responsible for it and the outcomes we are trying to influence. That is the role I continue to play with MembersFirst.',
            'I have not put performance figures on this page. The reporting belongs to the credit union, and numbers go up here only once they are theirs to publish and mine to stand behind.', nav='Why it lasts'),
        quote('&#8220;Amber is a true asset to the marketing industry. MembersFirst is lucky to have her as part of our Team.&#8221;',
              'LM', 'Lily McAuliffe', 'Executive Vice President, MembersFirst CT FCU', tint='q-peach'),
        artbutton('See the campaign work', '/full-mfcu-loan.webp',
                  'A personal loan campaign flyer. Every asset went through NCUA compliance review.', count=3, more='[[&quot;/full-mfcu-referral.webp&quot;,&quot;MembersFirst CT member referral card.&quot;],[&quot;/full-mfcu-join.webp&quot;,&quot;MembersFirst CT membership flyer with rates, locations and a member testimonial.&quot;]]'),
        # Section 8 of the brief, her wording. Quiet by design: it states
        # who did what without turning into a disclaimer.
        attrib('Marketing program results reflect work completed in collaboration with an '
               'external agency. My role includes strategic direction, marketing '
               'prioritization, performance evaluation and selected direct implementation.'),
    ],
    related=[('/projects/robert-james-restoration', 'Consulting &amp; client work',
              'Robert James Restoration',
              'The other long client relationship: nine years as the marketing function for an owner-run business.'),
             ('/projects/marketing-function-next-stage', 'Leadership &amp; growth',
              'Building a marketing function for its next stage of growth',
              'What the same leadership looks like with a department rather than an agency behind it.')],
    cta=CTA_CONSULT,
))

# ---- 7. Robert James Restoration ----------------------------------------
CASES.append(dict(
    slug='robert-james-restoration',
    crumb='Robert James Restoration',
    title='Robert James Restoration | Building a Brand and a Presence From Nothing',
    desc='The whole marketing presence for a restoration business: brand identity, website, business email, social media and review management, built from nothing and still running nine years on.',
    eyebrow=CLIENT_CAT,
    h1='Building a presence for a business that ran on referrals',
    intro='Restoration work arrives by word of mouth. Robert James had the reputation and none of the things a reputation needs to point at, so we built the whole presence from the ground up.',
    meta=[('Client', 'Robert James Restoration'),
          ('Industry', 'Restoration services'),
          ('Role', 'Consultant, and still the marketing partner'),
          ('Focus', 'Brand identity, website, business email, social media, review management, AI systems consulting')],
    lead='Nine years on, the business still runs its marketing on that foundation.',
    blocks=[
        sec('The engagement',
            'A restoration business doing good work and ready to build a real presence around it. There was no brand, no website and nothing for a referral to look up afterwards, which in a trade where people check before they call is a gap between the reputation and the business it could bring in.'),
        sec('What I built',
            'The brand itself, from the ground up, and the website it lives on. Business email accounts, so correspondence came from the company rather than from a personal address. The social media presence and the content behind it. Review management, which in restoration is the closest thing there is to advertising.',
            'The work did not stop at launch. Nine years on I am still the marketing partner, which lately has included consulting on where AI genuinely supports the business and where it does not.'),
        artbutton('See the website', '/full-rjr-home.webp',
                  'The homepage. The site also carries a projects page and a services page.', count=3, more='[[&quot;/full-rjr-projects.webp&quot;,&quot;The projects page, showing before and after restoration work.&quot;],[&quot;/full-rjr-services.webp&quot;,&quot;The services page.&quot;]]'),
        sec('What changed',
            'The business was, and still largely is, referral-driven. What the brand and the website added was a second way in. With a presence to be found and reviews actively managed, enquiries started arriving from search and from Google reviews on top of the referrals, from people who had never met anyone who had used them.',
            'That is the quiet value of this kind of groundwork for a local service business. It does not replace word of mouth. It gives word of mouth somewhere to land, and it keeps working while nobody is tending it.'),
    ],
    related=[('/projects/a2-exteriors', 'Consulting &amp; client work',
              'A2 Exteriors',
              'A brand built from nothing and carried onto the print a local service business runs on.'),
             ('/projects/membersfirst-credit-union', 'Consulting &amp; client work',
              'MembersFirst CT Federal Credit Union',
              'Marketing strategy for a community credit union, in partnership with an external agency.')],
    cta=CTA_CONSULT,
))

# ---- 8. A2 Exteriors -----------------------------------------------------
CASES.append(dict(
    slug='a2-exteriors',
    crumb='A2 Exteriors',
    title='A2 Exteriors | A Brand Built From the Ground Up',
    desc='Brand identity for a pressure washing company, built from nothing and carried onto the print that local service work actually runs on: yard signs, door hangers and flyers.',
    eyebrow=CLIENT_CAT,
    h1='A brand built from the ground up, carried onto every job site',
    intro='A small pressure washing company doing quality work, ready for a brand to match it.',
    meta=[('Client', 'A2 Exteriors'),
          ('Industry', 'Pressure washing'),
          ('Role', 'Consultant'),
          ('Focus', 'Brand identity, print and signage, marketing planning')],
    blocks=[
        sec('The engagement',
            'A small pressure washing company doing quality work, ready for a brand to match it. Built from the ground up and carried onto what local service work actually runs on: yard signs, door hangers, flyers, the whole print kit. A consistent look on every job site and doorstep in the service area.'),
        quote('&#8220;I knew I needed to do more with marketing, but I was honestly overwhelmed and didn&#8217;t know where to start. Amber helped me make sense of it and gave me a plan that actually felt doable.&#8221;',
              'AA', 'Anthony Aubrey', 'Owner, A2 Exteriors', tint='q-sage'),
        artbutton('See the print work', '/full-a2-sign.webp',
                  'The yard sign. The same identity carries onto door hangers and flyers.', count=2, more='[[&quot;/full-a2-hanger.webp&quot;,&quot;A2 Exteriors fall clean-up door hangers: the seasonal offer on the front, an instant-quote checklist and contact form on the back.&quot;]]'),
    ],
    related=[('/projects/robert-james-restoration', 'Consulting &amp; client work',
              'Robert James Restoration',
              'The same groundwork for a trade business, still running nine years on.'),
             ('/projects/membersfirst-credit-union', 'Consulting &amp; client work',
              'MembersFirst CT Federal Credit Union',
              'What a client engagement looks like once it becomes a strategy role.')],
    cta=CTA_CONSULT,
))

# ---- 9. Business intelligence -------------------------------------------
CASES.append(dict(
    slug='business-intelligence',
    crumb='Building the reporting the business plans from',
    title='Marketing Intelligence for Business Decisions | Amber Fugedi',
    desc='Designing and building an internal application that brings years of marketing reporting into one place, so every function can reach the same figures and see how current they are.',
    eyebrow=SYS_CAT,
    h1='Building the reporting the business plans from',
    intro='Years of marketing data and reporting already existed. Bringing it into one place meant a quarter could be read against the same quarter two years back directly, and that history could inform the next decision.',
    meta=[('Context', 'Built inside an employer and owned by them'),
          ('Role', 'Designed and built it'),
          ('Focus', 'Business intelligence, application design, marketing reporting'),
          ('Built with', 'Claude, a feature at a time, on top of existing reporting')],
    blocks=[
        sec('The business context',
            'The business had years of marketing data and years of reporting. What it did not have was a way to put a quarter next to the same quarter two years back without someone spending the better part of a week assembling it.',
            'Numbers that take a week to assemble do not get used. So the history sat there, and the decisions that should have been informed by it were made on whatever was closest to hand.'),
        sec('What it had to answer',
            'I started from the decisions rather than from the data. What does each role actually have to decide, and what would need to be in front of them to decide it well? Reporting built from that question looks different from reporting built from whatever the systems happen to export.', nav='What it answers'),
        sec('What I built',
            'I designed the application around those decisions and built it myself, a feature at a time, with Claude, on top of the reporting already in place. Building it rather than specifying it meant it could change as fast as the questions did, which is most of the reason it got finished.'),
        sec('What it changed',
            'Every function reaches the same figures. Every page carries the date it was pulled, so the age of a number is never in question, and a quarter can be read against the same quarter two years back directly.',
            'It supports three things specifically: <strong>historical benchmarking, attribution analysis and investment decisions.</strong> Those are not three reports, they are one argument. What did we do, what did it return, and what should we do next with the money.',
            'The planning work downstream of it benchmarks against previous years rather than against last quarter, because the previous years are finally reachable. Conversations start from the evidence instead of from assembling it.'),
        sec('The wider build, and taking it to the board',
            'The application sits alongside custom AI assistants and a marketing operating model I developed in the same period. <strong>I presented the AI solution to the board.</strong>',
            'That is the part worth saying out loud, because building something internally is only half of it. A tool that nobody above you has agreed to is a personal productivity habit. Getting it in front of the people who decide what the business invests in is what turns it into infrastructure, and it means being able to explain what it does, what it costs and what it is not, to an audience with no reason to be charitable about any of the three.', nav='The wider build'),
        artbutton('See the application', '/business-intelligence-demo.mp4',
                  'An illustrative mock-up of a marketing intelligence application. The company, the screens and the figures in it are invented.',
                  poster='/business-intelligence-poster.webp'),
        sec('Ownership and what is shown here',
            'The application was built inside an employer and is owned by them. The demonstration above is an illustrative mock-up built for this site: the company, the screens and the figures in it are invented, and no part of it reproduces the original.', nav='Ownership'),
    ],
    related=[('/projects/marketing-function-next-stage', 'Leadership &amp; growth',
              'Building a marketing function for its next stage of growth',
              'The rebuild this reporting was built to serve.'),
             ('/projects/demand-generation-to-revenue', 'Leadership &amp; growth',
              'Connecting demand generation to revenue',
              'The commercial question the reporting had to answer.')],
    cta=CTA_HIRE,
))

# ---- 10. Core Values Team ------------------------------------------------
# Organizational leadership outside marketing. Anonymous by instruction:
# no company, no logos, no dates or years, no employee names, no
# confidential feedback. Evergreen, so it carries no figures either.
#
# What is NOT here, because Amber's brief says to verify it before it is
# described publicly and no documentation was available: the number of
# chairs and their named areas, who built the reading application, named
# examples of initiatives run without her, and any engagement, survey or
# participation numbers. Each of those is written qualitatively instead
# of guessed at. (2026-12-11)
CASES.append(dict(
    slug='culture-team',
    crumb='Building a culture team designed to sustain itself',
    title='Building a Culture Team Designed to Sustain Itself | Organizational Leadership',
    desc='Transforming an employee-led culture initiative into a strategic, cross-functional team: clearer direction, distributed leadership, and professional development opportunities for the people on it.',
    eyebrow=LEAD_CAT,
    h1='Building a culture team designed to sustain itself',
    intro='As Director of the Core Values Team, I transformed an employee-led culture initiative into a strategic, cross-functional team focused on improving employee satisfaction, strengthening company culture and creating meaningful opportunities for professional development.',
    meta=[('Role', 'Director, Core Values Team'),
          ('Context', 'B2B technology organization'),
          ('Scope', 'Company-wide, cross-functional leadership'),
          ('Focus', 'Organizational development, employee experience and talent development')],
    anon=True,
    qual=[('Employee satisfaction', 'Improved employee satisfaction and employee experience.'),
          ('Career advancement', 'Greater visibility, cross-training and opportunities for growth, including promotions.'),
          ('Company morale', 'Improved company-wide morale and stronger cross-functional connections.'),
          ('Team independence', 'A team able to plan, decide and execute on its own.')],
    blocks=[
        sec('The opportunity',
            'The culture initiative I inherited was doing something valuable. People across the company had a place to connect with colleagues outside their own function, volunteers were giving real time to it, and the programs people liked were well liked.',
            'I saw an opportunity to build on that foundation. What the team did not yet have was a stated purpose, measurable objectives, defined ownership of its programs, or a clear connection to company values and business priorities. Adding those would let the same effort go further.',
            nav='The opportunity'),
        sec('Building a strategic culture function',
            'I started with a purpose the team could state and agree on, which made it possible to decide what the team should and should not take on. From there the work got <strong>quarterly objectives tied to company values and organizational priorities</strong> rather than to a calendar of occasions.',
            'I created <strong>chair positions with defined areas of responsibility and real decision-making authority</strong>, and made initiative ownership explicit so every program had someone accountable for it. A consistent planning and meeting cadence, centralized documentation and shared resources meant running a program became repeatable rather than reinvented each time. The team\u2019s work moved into Notion alongside the rest of the company\u2019s planning, which made it visible as an established program.',
            'I also reviewed the existing programs against the new objectives and prioritized by what employees needed and what the team could resource. That review is what freed up the time for everything else.',
            nav='The function'),
        ba('Starting point', 'Capabilities established', [
            ('Activity-led planning', 'Quarterly strategic objectives'),
            ('Informal initiative ownership', 'Defined leadership responsibilities'),
            ('Individual program coordination', 'Repeatable programs and processes'),
            ('Volunteer participation', 'Employee-led decision-making'),
            ('Employee connection', 'Employee experience and professional development'),
        ]),
        sec('Creating opportunities beyond job descriptions',
            'One of my priorities was giving people room to develop skills and gain visibility beyond their everyday responsibilities. Chair positions, initiative ownership and cross-functional collaboration gave team members a way to lead projects, make decisions, work with colleagues outside their departments and take part in cross-training.',
            '<strong>The team became a platform for professional development.</strong> Members gained greater organizational visibility, developed new skills, participated in cross-training and, in some cases, moved into new roles or earned promotions. Several people showed capabilities that their existing roles had not called for, which is useful information for an organization to have about its own people.',
            nav='People development'),
        path(['Leadership opportunities', 'Greater visibility', 'Cross-functional learning',
              'Professional development', 'Career advancement']),
        sec('Connecting employees and leadership',
            'The team built a more intentional way of understanding what employees needed: engagement and satisfaction surveys, anonymous feedback, and insight gathered during onboarding while it was still fresh. Recurring themes were aggregated and taken to executive leadership, then translated into the following quarter\u2019s priorities.',
            'The programs followed from that. Recognition and appreciation, professional development, knowledge sharing, onboarding, core values education, cross-functional engagement and community involvement, each owned by a named person and chosen against the quarter\u2019s objectives. A reading program is a good example of building something reusable: it became a small application with a shared reading feed, a leaderboard and support for multiple seasons, so later seasons cost almost nothing to run.',
            'Company-wide meeting time is scarce and culture programming competes for it. I worked with leadership on a compromise: culture kept a regular, lighter presence in the company-wide forum, and the deeper core values work moved into dedicated time of its own where it had room to go somewhere.',
            nav='Employees and leadership'),
        sec('What changed',
            '<strong>Employee satisfaction increased and overall company morale improved.</strong> Team members gained greater organizational visibility, developed new skills, took part in cross-training, and some went on to receive promotions. These were outcomes observed over the same period rather than results the team can claim sole credit for.',
            '<strong>Chairs planned and executed initiatives independently within their areas.</strong> Programs continued on their established cadence without my direct involvement, supported by documented processes, defined ownership and a planning rhythm the team ran itself.',
            'What I am most proud of is not the programs we created. It is the people who grew through them, and the team\u2019s ability to keep going without me in every decision.',
            nav='What changed'),
    ],
    related=[('/projects/marketing-function-next-stage', 'Leadership &amp; growth',
              'Building a marketing function for its next stage of growth',
              'The same approach applied to a marketing organization: structure, ownership and a function built to outlast the person who built it.'),
             ('/projects/business-intelligence', 'Systems, technology &amp; AI',
              'Building the reporting the business plans from',
              'Another case of building the infrastructure around the work rather than just doing the work.')],
    cta=CTA_HIRE,
))



# ---------- render -------------------------------------------------------
# Reconstructed 2026-12-10 after a regex that removed the last case block
# ran to end-of-file and took the renderer with it. Verified by rebuilding
# every page and diffing against the committed HTML.

PAGE = '''{head}  <main id="main">


    <header class="cst-head">
      <div class="wrap cst-head-grid">
        <div class="cst-head-copy">
          <p class="cst-eyebrow reveal">{cat}</p>
          <h1 class="reveal">{h1}</h1>
          <p class="cst-intro reveal">{intro}</p>{lead}{anon}
        </div>
        <aside class="cst-aside reveal" aria-label="Engagement details">
          <dl class="cst-meta">
{meta}
          </dl>
        </aside>
      </div>
{band}    </header>

    <div class="wrap cst-body">
{blocks}
    </div>

    <section class="cst-related" aria-labelledby="rel-title">
      <div class="wrap">
        <div class="cst-rel-panel reveal">
          <p class="cst-rel-eyebrow">Related work</p>
          <h2 class="cst-rel-h" id="rel-title">Explore more case studies.</h2>
          <ul class="cst-rel-grid">
{related}
          </ul>
          <p class="cst-rel-all"><a href="/projects">View all case studies<span aria-hidden="true">&nbsp;&rarr;</span></a></p>
        </div>
      </div>
    </section>

    <!-- ============ Pre-footer CTA ============ -->
    <section class="cta-band-wrap" aria-label="Get in touch">
      <div class="wrap">
        <div class="cta-band reveal">
          <h2>{cta_h}</h2>
          <p>{cta_p}</p>
          <a class="btn btn-arrow" href="{cta_href}">{cta_label}</a>
        </div>
      </div>
    </section>

  </main>

{foot}

  <script src="/main.js" defer></script>
</body>
</html>
'''

# Four fields now: the category eyebrow is what tells a reader why THIS
# pair was chosen for THIS page, which is the point of picking them on
# complementary competency rather than shipping the same two everywhere.
REL = ('              <li><a href="%s"><span class="cst-rel-tag">%s</span>'
       '<span class="cst-rel-name">%s</span>'
       '<span class="cst-rel-what">%s</span>'
       '<span class="cst-rel-go">Read the case study<span aria-hidden="true">&nbsp;&rarr;</span></span></a></li>')


# ---- 11. Autonomous AI prospecting agent --------------------------------
# Amber, 2026-12-18. Anonymous by instruction: no employer, no industry,
# no competitor, no data sources. She confirmed on 2026-12-18 that the
# figures are cleared for publication after I raised that these are a
# competitor's install-base size and her employer's displacement
# targeting, which is a different kind of figure from her own
# performance data. Carries no job title: "VP of Growth Marketing &
# Enablement" plus "B2B SaaS" is one click from a homepage that names
# the employer, so the hero says "In-house - B2B SaaS" and nothing more,
# the way the flagship does.
#
# Two brackets are hers and stay until she fills them: the ~150 hour
# estimate and the accuracy spot-check. No pipeline figure exists yet.
CASES.append(dict(
    slug='ai-prospecting-agent',
    # Strips jobTitle and worksFor: PERQ from this page's Person schema.
    # Missed on the first build: the page named nothing in its visible
    # text but its structured data still said VP of Growth Marketing &
    # Enablement at PERQ, beside 351/78%/120. A machine reading it got
    # exactly the pairing the anonymity exists to prevent. The other two
    # anonymous figure-bearing cases both set this; this one did not.
    anon=True,
    crumb='Finding the accounts the data could not',
    title='Autonomous AI Prospecting Agent | Amber Fugedi',
    desc='Designing and deploying an autonomous multi-agent AI research workflow that resolved thousands of unlinked websites into a ranked, account-level target list sales could act on.',
    eyebrow=SYS_CAT,
    h1='Finding the accounts the data could not',
    intro='A competitor&#8217;s customers were visible only as thousands of individual websites, with no link to the organizations that buy. The data providers could not make that connection, so there was no account-level view of the opportunity and no way to size it.',
    meta=[('Context', 'In-house &middot; B2B SaaS'),
          ('Role', 'Designed the system and the rules it runs on'),
          ('Focus', 'Competitive displacement, account research, AI enablement'),
          ('Built with', 'Claude, as a scheduled multi-agent workflow')],
    blocks=[
        sec('The opening nobody could reach',
            'The information was public and commercially useless at the same time. Thousands of sites, each one a customer of a competitor, and nothing connecting them to the organizations that actually sign contracts. Commercial data tools returned nothing on them.',
            'So there was no target list, no way to rank anyone by how much of the competitor&#8217;s footprint they represented, and no way to tell the business how large the opportunity was. The work that would have answered it was weeks of manual research nobody was going to do.',
            nav='The opening'),
        sec('What I built',
            'An autonomous multi-agent workflow that runs every weekday unattended. A main agent takes a hundred sites at a time from a shared database and splits them across four sub-agents running in parallel. Each one identifies the buying organization behind a site and records a verbatim evidence snippet for the match, or marks the site out-of-profile or unreachable.',
            'The main agent then merges the results, verifies that every site in the batch was accounted for, normalizes company names so the same organization does not appear three ways, writes everything back, and posts a short summary for review. A dashboard rolls it up into a ranked, exportable target list ordered by how much of the competitor&#8217;s footprint each account represents.'),
        sec('The hard part was judgment',
            'The plumbing is the easy half. What took the work was deciding what the agent should conclude: the buying company as against the owner or the vendor, in-profile as against out, and the point at which evidence is too thin to count as a match at all.',
            'Those rules are the difference between a list sales uses and a list sales stops trusting after the third wrong name.',
            nav='Judgment'),
        calls('The guardrails', [
            ('Research only',
             'No CRM writes. A bad run cannot reach the system of record; the worst case is a row in a staging database that a person rejects.'),
            ('Evidence for every match',
             'A verbatim snippet, so any row can be checked against its source in seconds. The output is auditable rather than asserted.'),
            ('No guessing',
             'Where the evidence is thin the agent marks the site instead of choosing the likeliest answer. That is why 3% came back unreachable rather than filled in.'),
            ('A full stop, not a partial write',
             'If anything breaks the run ends rather than leaving half a batch behind, because a half-finished batch is harder to notice than a failed one.'),
        ]),
        metrics('What it produced',
                [('351', 'ranked target accounts, covering roughly 2,100 competitor sites', 'first month, about 70% through the list'),
                 ('78%', 'of in-profile sites resolved to the organization behind them', '1,541 sites identified'),
                 ('120', 'competitor sites run by the largest single account', 'ten accounts run 33 or more')],
                'A target list that did not exist before, ranked by footprint so sales '
                'could start at the top. 2,300 sites researched in the first month, 3% '
                'unreachable. The identification rate is how often the agent found an '
                'answer, not how often the answer was right.'
                # Markers live in COMMENTS, the way every other one on the site does.
                # The first draft put them in the visible note, which would have
                # shipped "{{ADJUST}}~150 hours" to readers.
                '<!-- {{ADJUST}} The ~150 hour estimate is off the page until it has a '
                'defensible calculation behind it. It is the weakest figure in the set '
                'and the easiest to challenge; the page does not need it. -->'
                '<!-- {{ADJUST}} Add the accuracy spot-check once a sample is validated, '
                'e.g. "spot-checked 100 matches, X% correct". That turns the sentence '
                'above from a caveat into a result. -->'),
        sec('What it says about how I work',
            'I saw a commercial opening the tooling could not reach and built the system to work it. The principle underneath is auditable before clever: every match carries its evidence, the agent stops rather than half-finishes, and a person reads the summary before anyone acts on it.',
            'The pattern transfers. Any list of signals &#8212; websites, job posts, technology installs &#8212; resolves into ranked target accounts the same way, and the expensive part is never the research. It is deciding what counts as evidence and what to do when the evidence runs out.',
            nav='How I work'),
        anon(ANON_NOTE),
    ],
    related=[('/projects/business-intelligence', 'Systems, technology &amp; AI',
              'Building the reporting the business plans from',
              'The same instinct, pointed inward: build the thing the business cannot buy.'),
             ('/projects/demand-generation-to-revenue', 'Leadership &amp; growth',
              'Connecting demand generation to revenue',
              'Where a target list has to end up to matter.')],
    cta=CTA_HIRE,
))


def render(c, nav, foot):
    head = HEAD.format(title=c['title'], desc=c['desc'], slug=c['slug'],
                       crumb=c.get('crumb', c['h1']))
    # An anonymized case study must not carry the employer in its
    # structured data. See anonymize() in shell.py.
    if c.get('anon'):
        head = anonymize(head)
    head = head.replace('{nav}', nav) if '{nav}' in head else head + nav + '\n\n'
    lead = ('\n          <p class="cst-lead reveal">%s</p>' % c['lead']) if c.get('lead') else ''
    anon_b = ''
    meta = '\n'.join('            <div><dt>%s</dt><dd>%s</dd></div>' % kv for kv in c['meta'])
    band = ''
    # Qualitative outcomes: the same slot and the same rhythm as the
    # figures strip, without numerals. Four confirmed outcomes with a
    # short label and one line each. Used where the outcomes are real
    # but the figures are confidential or do not exist, which is the
    # whole situation on the culture team case. (2026-12-11)
    if c.get('qual'):
        lis = '\n'.join(
            '            <li><span class="cst-q-label">%s</span>'
            '<span class="cst-q-what">%s</span></li>' % (lab, what)
            for lab, what in c['qual'])
        band = ('\n      <div class="wrap">\n'
                '        <div class="cst-results cst-results-hero cst-qual reveal"'
                ' aria-label="Outcomes">\n'
                '          <ul class="cst-results-list">\n%s\n          </ul>\n'
                '        </div>\n      </div>\n' % lis)
    if c.get('band'):
        rows, note = c['band']
        # The same component the flagship uses, in the same place: the
        # hero results strip. It used to be .cst-band, a rounded
        # "Selected outcomes" panel sitting below the hero, so a reader
        # moving between case studies met two different figure
        # treatments doing one job (Amber, 2026-12-11: "you're not
        # keeping the same design on all the pages"). One component now,
        # and the figures are above the fold on every page that has
        # them. The rows carry the same three fields either way, so no
        # content moves.
        lis = '\n'.join('            <li><span class="cst-res-n">%s</span>'
                        '<span class="cst-res-w">%s</span>%s</li>'
                        % (f, w, ('<span class="cst-res-when">%s</span>' % wh) if wh else '')
                        for f, w, wh in rows)
        band = ('\n      <div class="wrap">\n'
                '        <div class="cst-results cst-results-hero reveal"'
                ' aria-label="Selected outcomes">\n'
                '          <ul class="cst-results-list">\n%s\n          </ul>\n'
                '          <p class="cst-res-note">%s</p>\n'
                '        </div>\n'
                '      </div>\n' % (lis, note))
    related = '\n'.join(REL % r for r in c['related'])

    # The sticky rail, where the page has enough sections to navigate.
    # Pages that do not get one keep exactly the markup they had, so a
    # short case study is not padded out to match a long one.
    blocks_html = '\n\n'.join(c['blocks'])
    rail = build_rail(blocks_html, c['cta']['cta_href'])
    if rail:
        blocks_html = ('     <div class="cst-layout">\n%s'
                       '      <div class="cst-flow">\n\n%s\n\n      </div>\n'
                       '     </div>' % (rail, blocks_html))
    # data-nav is a build-time carrier for the rail label, not output.
    blocks_html = re.sub(r' data-nav="[^"]*"', '', blocks_html)

    return PAGE.format(head=head, cat=c['eyebrow'], h1=c['h1'], intro=c['intro'],
                       lead=lead, anon=anon_b, meta=meta, band=band,
                       blocks=blocks_html, related=related,
                       foot=foot, **c['cta'])


def main():
    nav, foot = blocks()
    for c in CASES:
        page = render(c, nav, foot)
        path = os.path.join(OUT, 'work-%s.html' % c['slug'])
        open(path, 'w').write(page)
        print('wrote', path, len(page), 'chars')


if __name__ == '__main__':
    main()
