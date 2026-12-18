# Autonomous AI prospecting agent — write-ups

Source brief: Amber, 2026-12-18. For the resume and the site.

**Anonymity rule for this project: no employer, industry, competitor or
data source is named, anywhere, in any of the copy below.** Brackets are
Amber's and stay until she fills them.

---

## 1. Resume bullets

### For a marketing leadership role

- Designed and deployed an autonomous multi-agent AI prospecting workflow
  that resolved ~3,300 unlinked competitor websites into 351 ranked target
  accounts, giving sales its first account-level displacement list.

- Sized and prioritized a displacement opportunity sales could not see:
  351 accounts covering ~2,100 competitor sites, ranked by footprint, with
  the largest running 120 and ten running 33 or more.

- Cut an estimated [~150] hours of manual SDR research to minutes of
  oversight per run, with a scheduled agent that ran daily for a month
  unattended.

### For a RevOps / AI-enablement role

- Built an unattended multi-agent workflow on Claude that processes 100
  records per cycle across four parallel sub-agents, with batch state
  tracking, coverage verification and entity normalization written back
  to a shared database.

- Set the guardrails that made agent output safe for sales to act on:
  evidence snippet required for every match, research-only scope with no
  CRM writes, and a full stop rather than partial writes on failure.

- Researched 2,300 websites in month one at a 78% identification rate on
  in-profile sites and 3% unreachable, surfacing 292 net-new target
  accounts. [Add accuracy check if done, e.g. "spot-checked X matches with
  Y% accuracy."]

---

## 2. Website case study

### Problem

A competitor's install base existed only as roughly 3,300 individual
customer websites. Our data tools could not resolve them to the parent
companies that actually buy, so sales had no account-level target list
and no way to size the opportunity.

### Approach

I designed an autonomous multi-agent prospecting workflow, built on
Claude, that runs every weekday unattended. A main agent pulls 100 sites
at a time from a shared database and splits them across four sub-agents.
Each identifies the parent company and records a verbatim evidence
snippet, or marks the site out-of-profile or unreachable. The main agent
merges results, verifies coverage, normalizes names, writes back, and
posts a summary for review.

The judgment sits in rules I wrote: the buying company versus the owner
or vendor, in-profile versus out, and when evidence is too thin to count.
Research only, no CRM writes, evidence for every match, and a full stop
rather than partial writes if anything breaks.

### Results

First month, about 70% through the list: 2,300 sites researched, 3%
unreachable, parent company identified on 1,541 — a 78% hit rate on
in-profile sites. 292 accounts from the agent alone; with earlier data,
351 covering ~2,100 competitor sites, the largest running 120. Replaced
an estimated [~150] hours of manual research. [Add pipeline or
opportunities sourced if known.] [Add accuracy check if done.]

### What it shows about how I work

I build AI systems a sales team can act on, which means auditable before
clever: every match carries its evidence, the agent stops rather than
half-finishes, and a person reads the summary. The pattern transfers to
any list of signals.

---

## 3. LinkedIn "Featured" caption

> Designed an autonomous multi-agent AI agent that turned ~3,300
> unlinked websites into 351 ranked target accounts — and the guardrails
> that made sales trust the output.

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
