# Autonomous AI prospecting agent — write-ups

Source brief: Amber, 2026-12-18. For the resume and the site.

**Anonymity rule for this project: no employer, industry, competitor or
data source is named, anywhere, in any of the copy below.** Brackets are
Amber's and stay until she fills them.

---

## 1. Resume bullets

Each set leads with the resolution rate, because the fact that commercial
data tools returned nothing and this returned 78% is the rarest thing
here. Hours saved is demoted to one bullet: it is an estimate, it is
counterfactual, and it is the most common line in every AI pitch.

### For a marketing leadership role

- Resolved a target list commercial data vendors could not: designed an
  autonomous multi-agent AI workflow that identified the parent company
  behind 1,541 competitor-run websites, 78% of those in profile.

- Built sales its first account-level view of the opportunity — 351
  accounts covering ~2,100 competitor sites, ranked by footprint, the
  largest running 120 and ten running 33 or more.

- Ran it daily for a month with minutes of oversight per run, covering
  work estimated at [~150] hours of manual SDR research.

### For a RevOps / AI-enablement role

- Solved an entity-resolution problem commercial tooling could not:
  matched ~3,300 customer websites to parent companies at a 78% rate on
  in-profile sites, with 3% unreachable, via an unattended multi-agent
  workflow on Claude.

- Designed the batching and state model that let it run a month
  unattended: 100 records per cycle across four parallel sub-agents, with
  coverage verification and entity normalization written back to a shared
  database.

- Made the output safe for sales to act on — a verbatim evidence snippet
  required for every match, research-only scope with no CRM writes, and a
  full stop rather than partial writes on failure. [Add accuracy check if
  done, e.g. "spot-checked X matches with Y% accuracy."]

---

## 2. Website case study

### Problem

A competitor's customers were visible only as thousands of individual
websites, with no link to the organizations that buy. Our data
providers could not make that connection, so there was no account-level
view of the opportunity and no way to size it.

### Approach

I built the capability the business did not have. An autonomous
multi-agent workflow, designed on Claude, runs every weekday unattended:
a main agent takes 100 sites at a time and splits them across four
sub-agents, each identifying the buying organization behind a site and
recording a verbatim evidence snippet, or marking it out-of-profile or
unreachable. The main agent merges results, verifies coverage, normalizes
names, writes back, and posts a summary for review.

The hard part was judgment: the buying company versus the owner or
vendor, in-profile versus out, when evidence is too thin to count.
Research only, no CRM writes, evidence for every match, and a full stop
rather than partial writes if anything breaks.

### Results

351 ranked target accounts covering ~2,100 competitor sites — a target
list that did not exist before — the largest running 120 sites. The agent identified the organization behind 1,541
sites, 78% of those in profile, from 2,300 researched in month one.
An estimated [~150] hours of manual research. [Add pipeline or
opportunities sourced once sales has worked the list.] [Add accuracy
check if done.]

### What it shows about how I work

I saw a commercial opening our tooling could not reach and built the
system to work it. Auditable before clever: every match carries its
evidence, the agent stops rather than half-finishes, and a person reads
the summary. The pattern transfers to any signal list.

---

## 3. LinkedIn "Featured" caption

> Our data tools returned nothing on 3,300 websites. An autonomous AI
> agent I designed resolved 78% of them into 351 ranked target accounts,
> with evidence attached to every match.

Alternates if that runs long in the card:

> An autonomous AI prospecting agent that resolved ~3,300 websites into
> 351 ranked target accounts, with evidence attached to every match.

---

## 4. Interview talking points

### "How do you know the matches are right?"

Every match carries a verbatim evidence snippet, so any row can be checked
against its source in seconds — the output is auditable rather than
asserted. Where evidence is too thin, the agent marks the site rather than
picking the likeliest answer, which is why 3% came back unreachable
instead of being filled in. The hit rate I quote, 78%, is on in-profile
sites only; I separate "could not identify" from "not a fit" because they
mean different things to sales. [Add accuracy check if done.]

### "What happens when it breaks, or the model gets it wrong?"

Two decisions contain the blast radius. The scope is research only, with
no CRM writes, so a bad run cannot touch the system of record — the worst
case is a row in a staging database that a human rejects. And the workflow
stops completely rather than writing partial results, because a
half-finished batch is harder to detect than a failed one. The main agent
also verifies that every site in the batch was accounted for before it
writes anything, so silent gaps surface as failures.

### "What did you actually build, versus what the model did?"

Say it plainly: I did not code this from scratch. What I designed is the
part that makes it reliable — decomposing the work into a main agent and
four parallel sub-agents, the batching and state tracking that let it run
for a month without losing its place, the judgment rules that distinguish
a buying company from an owner or vendor, the evidence standard, and the
human-review loop. The model does the research. The design is what makes
the research trustworthy enough for a sales team to work from.

### If there is time: "Where else would you use this?"

Any list of signals — websites, job posts, technology installs, funding
events — resolves into ranked target accounts the same way. The expensive
part was never the research; it was deciding what counts as evidence and
what to do when the evidence runs out.

---

## Note for when this goes on the site

Do not put the job title on the case study page. "VP of Growth Marketing
& Enablement" plus "B2B SaaS company" is one click from the homepage,
which says "I lead growth marketing at PERQ" and names PERQ in the
JSON-LD. The flagship case study handles this by labelling itself
"In-house · B2B SaaS" with no title and no company; match that.

This page would carry figures, so the 2026-12-02 decision applies in
full: the data stays anonymous, the employment stays public, and the two
do not meet.
