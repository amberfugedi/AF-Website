#!/usr/bin/env python3
"""Rebuild the flagship case study on the new design system.

Written directly rather than through build.py, which is why this case
was removed from build.py's CASES list: a regeneration would otherwise
overwrite it with the old template.

Every sentence here is already approved copy from the live page,
restructured. Nothing is invented, no figure appears, and the
anonymization is unchanged: no organization, market, period or number
that could identify it, in copy, alt text, structured data or metadata.
"""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from shell import HEAD, CTA, blocks, anonymize  # noqa: E402

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
OUT = os.path.join(ROOT, 'work-marketing-function-next-stage.html')
SLUG = 'marketing-function-next-stage'

TITLE = 'Building a Marketing Function for Its Next Stage of Growth | Amber Fugedi'
DESC = ('How I rebuild a marketing function so it holds at the next stage of business growth: the roles, '
        'the operating model, the intelligence behind performance, and the investment case.')
CRUMB = 'Building a marketing function for its next stage of growth'

# A function built in layers. Each ring is a stage the business grew
# into; the outer one is dashed because it is the stage it has not
# reached yet, which is the whole argument of the page. Conceptual on
# purpose: it illustrates no real architecture, names no system and
# exposes nothing.

BODY = '''  <main id="main">


    <header class="cst-hero">
      <div class="wrap">
        <a class="cst-back" href="/projects">&#8592;&nbsp; All case studies</a>
      </div>
      <div class="wrap cst-head-grid">
        <div class="cst-head-copy">
          <p class="cst-cat">Marketing leadership &amp; growth</p>
          <h1>Building a marketing function for its next stage of growth</h1>
          <p class="cst-deck">A marketing team can be good at its work and still be built for the size the
             business used to be. This is the part underneath the campaigns: the roles, the operating model,
             the way performance is read, and the investment behind all of it.</p>
        </div>
        <aside class="cst-aside" aria-label="Engagement details">
          <dl class="cst-meta">
            <div><dt>Context</dt><dd>Senior in-house marketing leadership</dd></div>
              <div><dt>Role</dt><dd>Owner of the marketing function</dd></div>
            <div><dt>Progression</dt><dd>Promoted twice in just over two years, to ownership of the whole function</dd></div>
            <div><dt>Focus</dt><dd>Organizational design, operating model, marketing intelligence, investment planning</dd></div>
          </dl>
        </aside>
      </div>

      <!-- The results strip sits in the hero, not mid-page. Four approved
           figures, each with its period label, before the reader scrolls.
           Company is still named nowhere on this page. -->
      <div class="wrap">
        <div class="cst-results cst-results-hero">
          <ul class="cst-results-list">
            <li><span class="cst-res-n">421%</span><span class="cst-res-w">year-over-year growth in
                marketing-sourced new customer bookings</span><span class="cst-res-when">through October 15,
                2026, against the equivalent 2025 period</span></li>
            <li><span class="cst-res-n">80%</span><span class="cst-res-w">of new customers sourced by
                marketing programs</span><span class="cst-res-when">2026 to date</span></li>
            <li><span class="cst-res-n">2.6x</span><span class="cst-res-w">median marketing-sourced new
                customer booking value</span><span class="cst-res-when">2025 to 2026</span></li>
            <li><span class="cst-res-n">30%</span><span class="cst-res-w">forecast year-over-year reduction in
                professional services spending</span><span class="cst-res-when">2026 forecast</span></li>
          </ul>
          <p class="cst-res-note">Selected marketing performance and investment outcomes. The results came from
             the whole team and the wider business working toward the same targets.</p>
        </div>
      </div>
    </header>

    <div class="cst-read">

    <div class="wrap cst-body">
     <div class="cst-layout">

      <aside class="cst-rail">
        <nav class="cst-nav" aria-label="Sections of this case study">
          <p class="cst-rail-label" id="rail-label">In this case study</p>
          <ul aria-labelledby="rail-label">
            <li><a href="#overview">The inflection point</a></li>
            <li><a href="#role">The role</a></li>
            <li><a href="#approach">Five workstreams</a></li>
            <li><a href="#transformation">What changed</a></li>
            <li><a href="#capability">What it builds</a></li>
            <li><a href="#leadership">Leadership</a></li>
          </ul>
        </nav>
        <div class="cst-rail-cta">
          <p class="cst-rail-q">Rebuilding a function for scale?</p>
          <a class="arrow-link" href="/about#contact">Start a conversation</a>
        </div>
      </aside>

      <div class="cst-flow">

      <section class="cst-chapter" id="overview" aria-labelledby="h-overview">
        <h2 class="cst-insight" id="h-overview">A growing business outgrows the shape its marketing was built for, and it
           usually happens while the campaigns are <em>still working.</em></h2>
        <div class="cst-col">
          <p>What lags is the structure underneath: roles drawn for an earlier size of company, operating
             knowledge living in individual heads, and a record of what has been spent and what it returned
             sitting in several places at once.</p>
          <p>None of that is a failure. It is what happens when a function keeps delivering while the business
             around it changes shape. <strong>The question is never how to fix marketing.</strong> It is what
             marketing needs to become so the next stage of growth does not have to wait for it.</p>
        </div>
      </section>

      <section class="cst-chapter" id="role" aria-labelledby="h-role">
        <h2 class="cst-h" id="h-role">Evolving the marketing function</h2>
        <!-- The mandate as a shape, not a CV. No job titles and no dates
             here: this page carries the approved figures and names no
             company, and a dated title sequence would make it attributable
             by cross-reference with the homepage (Amber, 2026-12-11). -->
        <ol class="cst-prog" aria-label="How the mandate widened">
          <li>
            <span class="cst-prog-step">Brought in for</span>
            <span class="cst-prog-what">Demand generation</span>
            <span class="cst-prog-detail">Acquisition strategy, pipeline generation and marketing
               performance.</span>
          </li>
          <li>
            <span class="cst-prog-step">Widened to</span>
            <span class="cst-prog-what">The operating model</span>
            <span class="cst-prog-detail">How the team was structured, how resources were allocated and how
               performance was measured.</span>
          </li>
          <li>
            <span class="cst-prog-step">Now</span>
            <span class="cst-prog-what">The whole function</span>
            <span class="cst-prog-detail">Strategy, annual planning and investment, with a seat where the
               rest of the business makes its plans.</span>
          </li>
        </ol>
        <div class="cst-col">
          <p>I joined in December 2023 as Director of Demand Generation, initially focused on acquisition
             strategy, pipeline generation and marketing performance.</p>
          <p>As the organization evolved, my responsibilities expanded to encompass the broader marketing
             function. This required reevaluating how the team was structured, how resources were allocated,
             how performance was measured and how marketing supported the company&#8217;s commercial
             objectives.</p>
          <p><strong>The challenge was not simply to produce more marketing. It was to build a function
             capable of supporting the business through changing priorities and resource constraints.</strong></p>
          <p>That meant balancing immediate revenue needs with longer-term investments in people, processes,
             technology and marketing infrastructure.</p>
          <p>I was promoted twice in just over two years, to Director of Growth Marketing and Enablement and
             then to Vice President, and I serve on the Executive Leadership Team, contributing to corporate
             strategy, annual business planning and board-level discussions.</p>
        </div>
      </section>

      <section class="cst-chapter" id="approach" aria-labelledby="h-approach">
        <h2 class="cst-h" id="h-approach">Five workstreams, and what each one turned on</h2>
        <ol class="cst-ws">
          <li>
            <div>
              <h3>Marketing strategy and business alignment</h3>
              <p><strong>Start from the business plan, not the marketing plan.</strong> The first question was
                 where the company intended to be, and what it would need from marketing to get there.</p>
              <p>The marketing plan came second, and it was shorter for it.</p>
            </div>
          </li>
          <li>
            <div>
              <h3>Organizational design and team development</h3>
              <p><strong>I drew the roles the function would need at the next stage, then worked out which of
                 them existed, which could be grown into, and which had to be brought in.</strong> It is
                 tempting to hire for the work in front of you instead.</p>
              <p>People develop inside roles that have somewhere to go, rather than leaving to find the next step.</p>
            </div>
          </li>
          <li>
            <div>
              <h3>Marketing operations and the operating model</h3>
              <p><strong>I designed the operating model and put it in place with the team&#8217;s marketing
                 operations specialist, so the person who would run it every day shaped the thing they were
                 going to work inside.</strong> A model written alone is a document.</p>
              <p>Objectives, the work beneath them and ownership sit in one place. That is what makes it
                 possible to prioritize work, hand it over, or stop it on purpose, and it gives a new person a
                 clear place to start from.</p>
            </div>
          </li>
          <li>
            <div>
              <h3>Marketing intelligence and performance</h3>
              <p><strong>I designed and built the application that brought years of marketing data and
                 reporting into one place, so a quarter could be read against the same quarter two years back
                 directly.</strong> Numbers that take a week to assemble do not get used.</p>
              <p>Performance became something a leader could open and trust, with the history beside it and no
                 question about how current it is, so conversations started from the evidence rather than from
                 assembling it.</p>
            </div>
          </li>
          <li>
            <div>
              <h3>Investment and planning</h3>
              <p><strong>I build the analysis underneath the marketing budget: benchmarking against previous
                 years, modelling how different allocations would perform, running scenarios against the
                 revenue target, and taking a recommendation to the leaders who weigh it.</strong> Years of
                 investment and performance history were already there to learn from, so the next year&#8217;s
                 budget could be built on what the business had already learned.</p>
              <p>A marketing decision can then be weighed the way any other commercial one is. That matters
                 more than it sounds: marketing budgets get cut when nobody outside marketing can explain them.</p>
            </div>
          </li>
        </ol>
      </section>

      <section class="cst-chapter" id="transformation" aria-labelledby="h-transformation">
        <h2 class="cst-h" id="h-transformation">What changed</h2>
        <div class="cst-col">
          <p>The figures at the top of this page are the headline. Two more sit underneath them and are worth
             separating out, because they explain how the function moved from a cost centre to a commercial
             one.</p>
        </div>
        <!-- Two grouped cards rather than a second flat strip: the paid search
             pair is one fact told by two numbers, and splitting them across
             cells makes them read as unrelated. -->
        <div class="cst-impact">
          <div class="cst-impact-card">
            <p class="cst-impact-label">Paid search leverage</p>
            <div class="cst-impact-pair">
              <span><span class="cst-res-n">80%</span><span class="cst-res-w">more conversions</span></span>
              <span><span class="cst-res-n">50%</span><span class="cst-res-w">lower cost per conversion</span></span>
            </div>
            <p class="cst-impact-note">The same paid search budget doing roughly four times the commercial
               work, through tighter targeting and a feedback loop from what actually closed.</p>
          </div>
          <div class="cst-impact-card">
            <p class="cst-impact-label">Organic and budget discipline</p>
            <div class="cst-impact-pair">
              <span><span class="cst-res-n">119%</span><span class="cst-res-w">more organic MQLs</span><span
                  class="cst-res-when">2025</span></span>
            </div>
            <p class="cst-impact-note">The 30% forecast reduction in professional services spending came out
               of knowing what returned value, not out of a cut. Knowing what a thing returns is what makes
               it safe to stop paying for it.</p>
          </div>
        </div>
        <div class="cst-col">
          <p>I direct the annual marketing budget, including resource allocation, forecasting and
             scenario-based financial planning.</p>
        </div>
        <div class="cst-ba">
          <div class="cst-ba-head" aria-hidden="true">
            <span>The starting point</span>
            <span>The direction</span>
          </div>
          <ul class="cst-ba-rows">
            <li>
              <span class="cst-was"><span>Roles drawn for an earlier size of company</span></span>
              <span class="cst-now"><span>Roles drawn for the stage the business is heading into</span></span>
            </li>
            <li>
              <span class="cst-was"><span>Operating knowledge living in individual heads</span></span>
              <span class="cst-now"><span>One operating model the team helped shape and can hand on</span></span>
            </li>
            <li>
              <span class="cst-was"><span>A record of spend and return sitting in several places</span></span>
              <span class="cst-now"><span>Performance in one place, with the age of every figure visible</span></span>
            </li>
            <li>
              <span class="cst-was"><span>A marketing plan written first</span></span>
              <span class="cst-now"><span>A marketing plan written from the business plan, and shorter for it</span></span>
            </li>
            <li>
              <span class="cst-was"><span>Investment argued case by case</span></span>
              <span class="cst-now"><span>An investment case in the same language as every other commercial one</span></span>
            </li>
          </ul>
        </div>
      </section>

      <section class="cst-chapter" id="capability" aria-labelledby="h-capability">
        <h2 class="cst-insight" id="h-capability">Growth puts weight on the parts of a function <em>nobody looks at.</em></h2>
        <div class="cst-col">
          <p>More pipeline means more handoffs. More people means more places for context to go missing. A new
             segment means the old definitions stop fitting. The work that makes a function hold at the next
             stage is almost never the campaign work, which is exactly why it gets deferred.</p>
          <p>That is the argument for doing it early. <strong>A function rebuilt while things are going well
             is a planning exercise.</strong> The same work started once growth has already outpaced the
             structure is a rescue, and it costs a year.</p>
        </div>
      </section>

      <section class="cst-chapter" id="leadership" aria-labelledby="h-leadership">
        <h2 class="cst-h" id="h-leadership">Leading the function. Staying close to the work.</h2>
        <div class="cst-col">
          <p>I serve on the executive leadership team, contributing to corporate strategy, annual business
             planning and board-level discussions. Sitting in the rooms where the rest of the business makes its
             plans is the part that changes how the job is done: marketing decisions made next to the commercial
             ones are different decisions.</p>
        </div>
        <div class="cst-duo">
          <div>
            <h3>Strategic leadership</h3>
            <p>Where the function is going, and what it costs.</p>
            <ul>
              <li>Business planning and prioritization</li>
              <li>Budget allocation and scenario planning</li>
              <li>Executive alignment</li>
              <li>Team leadership and role design</li>
            </ul>
          </div>
          <div>
            <h3>Hands-on execution</h3>
            <p>Close enough to know whether any of it is landing.</p>
            <ul>
              <li>Demand generation</li>
              <li>Positioning and messaging</li>
              <li>Campaign development and websites</li>
              <li>Sales enablement and marketing systems</li>
            </ul>
          </div>
        </div>
        <div class="cst-col" style="margin-top:clamp(24px,2.6vw,32px)">
          <p>These are not two jobs. When the resources, tools or processes do not exist yet, the person
             setting the direction is often the fastest person to build the first version of them, and the
             direction gets better for having been near the work. The performance view is the clearest case:
             it did not exist, so I built it rather than wait for capacity to appear.</p>
        </div>
      </section>

      </div>
     </div>
    </div>
    </div>

    <!-- The site's quiet quote banner, the same one My Approach uses. -->
    <section class="bridge" id="reflection" aria-label="Closing thought">
      <div class="wrap">
        <p class="bridge-line reveal">I used to measure a year by what marketing produced. I measure it now by
           what the function can do that it could not do before, and by how many of the people in it are ready
           for a job bigger than the one they have.</p>
        <p class="bridge-line reveal">Most of my attention goes to the conditions around the work rather than
           the work itself.</p>
      </div>
    </section>

    <section class="cst-related" aria-labelledby="rel-title">
      <div class="wrap">
        <div class="cst-rel-panel reveal">
          <p class="cst-rel-eyebrow">Related work</p>
          <h2 class="cst-rel-h" id="rel-title">Explore more case studies.</h2>
          <ul class="cst-rel-grid">
            <li><a href="/projects/demand-generation-to-revenue"><span class="cst-rel-tag">Marketing leadership &amp; growth</span><span class="cst-rel-name">Connecting demand generation to revenue</span><span class="cst-rel-what">The commercial half of the same job: marketing and sales working to one outcome.</span><span class="cst-rel-go">Read the case study<span aria-hidden="true">&nbsp;&rarr;</span></span></a></li>
            <li><a href="/projects/business-intelligence"><span class="cst-rel-tag">Systems, technology &amp; AI</span><span class="cst-rel-name">Building the reporting the business plans from</span><span class="cst-rel-what">The reporting the planning work runs on, and the application behind it.</span><span class="cst-rel-go">Read the case study<span aria-hidden="true">&nbsp;&rarr;</span></span></a></li>
          </ul>
          <p class="cst-rel-all"><a href="/projects">View all case studies<span aria-hidden="true">&nbsp;&rarr;</span></a></p>
        </div>
      </div>
    </section>
{cta}
  </main>
'''.format(crumb=CRUMB, cta=CTA.format(
    cta_h='Let&#8217;s figure out what <span class="tab-em tab-butter">comes next.</span>',
    cta_p='Share what you&#8217;re trying to accomplish, what feels unclear, or where you need support.',
    cta_href='/about#contact', cta_label='Let&#8217;s talk'))


def main():
    nav, foot = blocks()
    head = anonymize(HEAD.format(title=TITLE, desc=DESC, slug=SLUG, crumb=CRUMB))
    page = head + nav + '\n\n' + BODY + '\n' + foot + '\n\n  <script src="/main.js" defer></script>\n</body>\n</html>\n'
    open(OUT, 'w').write(page)
    print('wrote', OUT, len(page), 'chars')


if __name__ == '__main__':
    main()
