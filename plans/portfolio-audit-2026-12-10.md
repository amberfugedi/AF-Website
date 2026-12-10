# Portfolio overhaul: Phase 1 audit and content gap register

The brief asks for the audit before any change, and for the register as
a deliverable in its own right. This is both. No case study has been
rewritten yet.

Current state: 25 pages, 9 case studies. The brief was written against
26 and 10, before the PERQ merge on 2 December.

---

## A. Four places the brief meets a decision already made

Raising these rather than following them silently, per the standing rule
in CLAUDE.md. None of them stops the rest of the work.

### 1. The brief names PERQ. The site stopped naming it eight days ago.

Section 4 labels the first two case studies "PERQ Marketing Leadership"
and "PERQ Demand Generation and Revenue", and asks the flagship to tell
the story of her progression "from Director of Demand Generation to
broader marketing leadership and ultimately VP of Growth Marketing &
Enablement".

On 2 December you decided the company may be named as an employer but
never beside a performance figure. The named case study was merged into
the anonymous flagship and `/projects/perq` 301s there.

As labels the brief's names are harmless shorthand. **The live conflict
is the title sequence.** Putting "Director of Demand Generation to VP of
Growth Marketing & Enablement" on the anonymous case study puts the
single most identifying string on the page the anonymization is for. It
is already on About, where it belongs.

What I would do instead: keep the progression on the case study in the
form it is already in, "promoted twice in just over two years, to
ownership of the whole function", and leave the exact titles on About.
Say if you want the titles on the case study and I will move them.

### 2. $134K and $613K cannot go up, and as a percentage they disagree with a live figure

Section 4 gives marketing-sourced new-logo bookings of approximately
$134K in 2025 and $613K in 2026 YTD, to investigate and validate. The
brief is right that they are not approved for publication, and the
2 December rule rules out the amounts regardless.

Converted, they are **+357%**. The site already publishes **421%**
year-over-year growth in marketing-sourced new customer bookings. Two
different numbers for what sounds like the same thing.

They are probably two different measures: new-**logo** bookings against
new-**customer** bookings, and possibly different period ends. The
brief's own section 15 warns about exactly this. **Neither number moves
until the definitions and periods are reconciled**, and that is the
first question in the register below.

### 3. The hero graphic

Section 4 asks the flagship to "include a meaningful visual showing how
the marketing function evolved or how its operating model was
structured". On 20 November you removed the hero graphic because bespoke
artwork for every case study is more work than it is worth.

These are not quite the same thing: that was decorative hero art, this
is a content diagram that carries an argument. I read the brief as
asking for the second, which I think is right for the flagship and the
business intelligence page and wrong everywhere else. **One diagram per
page, only where it replaces explanation.** Confirm and I will build
them.

### 4. Breadcrumbs

Section 13 lists breadcrumbs under SEO. They came off the case studies
on 21 November at your request. The `BreadcrumbList` structured data
stayed, so search still has the trail. No action; noted so it does not
get reinstated by this brief.

---

## B. What the audit found

### The portfolio is one case study and eight stubs

| Case study | Words | Metrics | Visuals | Quote |
|---|---:|---:|---:|---:|
| Marketing function, next stage | 1,164 | 4 | 0 | 0 |
| Demand generation to revenue | 753 | 0 | 0 | 0 |
| Robert James Restoration | 427 | 0 | 1 | 0 |
| Marketing operations | 352 | 0 | 0 | 0 |
| Business intelligence | 299 | 0 | 0 | 0 |
| MembersFirst | 249 | 0 | 1 | 1 |
| A2 Exteriors | 247 | 0 | 1 | 1 |
| StormwaterONE | 239 | 3 | 0 | 1 |
| Scan-Optics | 222 | 2 | 0 | 0 |

**Six of nine are under 430 words.** Scan-Optics, which the brief wants
as the brand and go-to-market flagship, is the shortest page on the
site. Its entire "What I built" section is one sentence listing nine
activities. That is the gap between what the brief wants and what is
there, and almost none of it is a design problem.

### The second-biggest finding: one page has all the evidence

Four approved figures, and they are all on the flagship. Scan-Optics and
StormwaterONE carry three more between them. Five of the nine case
studies have no number at all, and the brief is right that they should
not have invented ones.

### Narrative overlap, measured

The brief suspects marketing operations overlaps the leadership
narrative. It does, and more than it looks: the flagship's workstream 3
("I designed the operating model and put it in place with the team's
marketing operations specialist") and workstream 5 (the investment
analysis) are both drawn from the operations page. The operations page
has 352 words, and roughly 200 of them now also appear on the flagship.

**Recommendation: merge it, as the brief allows.** What is left after
the overlap is removed is not a case study. 301 `/projects/marketing-
operations` to the flagship, the same pattern as PERQ. That takes the
portfolio to eight.

The counter-argument, which is real: the brief's section 10 wants
operations to own "operating infrastructure and execution systems" as a
distinct narrative. It could, but only with the planning cadences, the
capacity model and the onboarding material that are not in the repo
today. If you have those, it stays and becomes a strong page. If not, it
is padding.

### Three things the brief asks for that are already done

- The four categories it suggests already exist and already filter.
- The seven independent projects it lists are all on the Work hub as
  rows. They do not have pages, which I think is right.
- Em dashes, active voice and the banned-phrase list are already
  enforced by the stop-slop pass and the detector.

---

## C. Content gap register

Ordered by how much the answer changes the portfolio. Nothing here is
already in the repo.

### Priority 1. Reconcile the two bookings figures

**Case study:** demand generation to revenue, and the flagship.

$134K to $613K is +357%. The site publishes 421%. For both numbers:
what is the measure (new-logo or new-customer), what is the period end
on each side, and is the comparison period equivalent? One of these is
probably right for one page and wrong for the other.

Until this is settled the demand generation case study cannot carry a
single number, which is why it reads as abstract.

### Priority 2. Scope and authority on the flagship

Still the largest gap, and unchanged since 20 November. Any three of:
team size at the start and at the end, number of roles designed, the
marketing budget as an order of magnitude, the reporting line, the
period in months. Ranges are fine. None of it names a company.

### Priority 3. Team outcomes

The closing line of the flagship measures a year by "how many of the
people in it are ready for a job bigger than the one they have" and then
reports no number. How many were promoted, moved into a larger role, or
left for a bigger job with your support? A count, no names.

This is also the whole of the people-leadership case study the brief
asks about in section 6. With a number and two or three specifics it is
a section of the flagship. Without, it is neither.

### Priority 4. Scan-Optics, which needs the most and has the least

For the brand and go-to-market story the brief wants:

- What was the positioning before, in a sentence, and what did it become?
- What did the competitive or customer research actually tell you that
  changed the plan?
- Which of the nine activities in "What I built" did you personally do,
  which did you direct, and which did a team or agency run?
- Does the 115% have a definition and a comparison period? It is
  published; the brief is right to ask it be verified.
- Are the website, brand or messaging artifacts available to show?

### Priority 5. StormwaterONE's three figures

95% more qualified leads, about 36% less paid media spend, 35% higher
impression share, measured over 2019 to 2021. What counted as a
qualified lead, and is the 36% a comparison of the same two years?

### Priority 6. Business intelligence

The brief wants this repositioned from an app story to a decision-making
story. Available without you: what it enables, and that you designed and
built it. Needed from you:

- Who asked for what, before it existed? One concrete decision someone
  could not make.
- What did assembling a quarterly comparison take before, and after?
- Is it in use, by how many functions, and is it still running?

### Priority 7. MembersFirst, Robert James, A2 Exteriors

The same question for all three, which is the one that makes a client
page credible: **what did the engagement cover over its life, and what
is different now that was not before?** For MembersFirst specifically,
eight years is the headline and the page spends 249 words on it.

A2 Exteriors: the brief says do not present it as a revenue case until
performance data exists. Agreed. What is the honest status of each
deliverable, launched or not?

### Priority 8. Marketing operations, only if it survives

If you want it kept rather than merged: the planning cadence, the
capacity model, the onboarding material, and one anonymized artifact.
Without at least two of those, merge it.

---

## D. What I can do next without waiting

In the order I would take them:

1. **Merge marketing operations into the flagship**, with the redirect,
   unless you want it kept. One decision, and it removes the clearest
   duplication on the site.
2. **Rewrite Scan-Optics and StormwaterONE** to the structure the brief
   sets out, using only what is there. Both get meaningfully better on
   structure alone, even before new content.
3. **Reposition business intelligence** around the decision it enables
   rather than the application, from material already on the page and on
   the operations page.
4. **Rebuild the Work hub's featured section** to the brief's hierarchy:
   one flagship card, two supporting.
5. **Document the case study system** in the design documentation, which
   section 17 asks for and which does not exist yet as a written spec.

Items 2 to 5 need nothing from you. Item 1 needs one word.

The demand generation case study, which the brief ranks second, is
blocked on Priority 1 above. Rewriting it before the figures are
reconciled would mean writing around the numbers again, which is exactly
what makes it abstract now.
