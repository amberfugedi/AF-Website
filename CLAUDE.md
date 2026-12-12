# AF-Website — amberfugedi.com

Personal marketing site for Amber Fugedi (senior marketing leader and
consultant, CT). Twenty-five plain HTML pages + shared `styles.css`/
`main.js`. No framework, no build step. Only external dependency:
Google Fonts.

The exception is the merch shop, unlisted: `/merch` (`merch.html`),
`/merch/<product>` (`merch-product.html`, one template for every
product) and `/merch/bag` (`merch-bag.html`), all driven by `shop.js`,
plus three Netlify Functions in `netlify/` that talk to Printify and
Stripe. Keys live in Netlify env vars, never in the repo. The three
merch pages carry the shared nav/footer too, so they are pages
twenty-six to twenty-eight to keep in sync. Setup and launch steps: TODO.md section 1c.

Sixteen of those are the original pages. The other nine are the case
study pages, `work-<slug>.html`, each served at `/projects/<slug>`.
They share one editorial template (the `cst-*` block in `styles.css`)
and are generated so the nav and footer cannot drift. **The generators
are the source of truth, and they live in `tools/gen/`:** `build.py`
builds seven of the pages, `flagship.py` builds
`marketing-function-next-stage`, and `shell.py` lifts the nav and footer
from `projects.html` at build time. Run them from `tools/gen/`.
`/projects` is the portfolio hub: previews only, four categories,
filtered client-side with an anchor-link fallback.

## Before touching design or UI

1. Read `design-system/DIGITAL-SYSTEM.md` first — the normative
   reference for type, colour, spacing, containers, radius, cards and
   panels, icons, buttons, backgrounds, explainer graphics and
   breakpoints. It says what is true now.
   Then `design-system/MASTER.md` — the change log, in order, with the
   reasoning behind every decision and the traps that have been hit.
   Where the two disagree, the newer MASTER entry wins and
   DIGITAL-SYSTEM.md needs updating.
2. The ui-ux-pro-max skill is installed in `.claude/skills/`. Search its
   database when making design decisions:
   `python3 .claude/skills/ui-ux-pro-max/scripts/search.py "<query>" --domain <style|color|typography|ux|chart|landing>`
   Treat results as reference, not gospel — the established pastel-aura
   brand wins over generated recommendations.
3. The stop-slop skill (`.claude/skills/stop-slop/`) applies to all
   site copy: no filler, no "not X, just Y" crutches, active voice,
   human subjects. Run its Quick Checks on any prose before shipping.
   Amber's own approved lines are exempt from mechanical rewrites.
4. Emil Kowalski's animation skills are installed (review-animations,
   improve-animations, animation-vocabulary, and others). Before
   changing any motion, check the change against
   `.claude/skills/review-animations/STANDARDS.md` — easing choice,
   duration tables, physicality, and interruptibility rules.

## Rules

- Nav and footer are duplicated in every page inside
  `<!-- SHARED NAV/FOOTER — keep in sync -->` blocks. Edit all
  twenty-five pages together. Only the current-item attribute differs:
  `aria-current="page"` on the page itself, `aria-current="true"` on
  Work for the nine case study pages, which are under Work rather than
  being it.
- Case study pages carry only the blocks their verified content fills.
  They are meant to differ in length and composition; do not normalise
  them, and do not add a section to one to complete the set.
- **Every case study page is generated. Edit `tools/gen/`, not the
  HTML.** A fix applied to the output is undone by the next build: on
  2026-12-10 the dollar figures came back that way. After any change,
  run both generators and check `git diff` on the pages you did not
  mean to touch.
- The `cs-` class prefix belongs to the course and consulting pages
  (`.cs-head`, `.cs-body`, `.cs-note`, `.cs-list`). The case study
  template is `cst-`, the Work hub is `pf-`.
- Never introduce text below 4.5:1 contrast. Coral and the pastels are
  fill-only; use the `-deep` tokens for text. There is no text grey
  outside `--ink`, `--body` and `--muted`.
- Colour coding is capped at two sets (the offers, the Expertise
  chapters). A per-column or per-category accent is a third and is not
  available; use the pastels as fill instead.
- All motion must respect `prefers-reduced-motion`; the motion budget in
  MASTER.md is closed — don't add effects beyond it.
- Keep `{{PLACEHOLDER}}` / `{{RESULT_n}}` / `{{ADJUST}}` markers intact
  until Amber supplies real values.
- Update `sitemap.xml` if pages are added/removed. Per-page titles,
  descriptions, OG tags, and JSON-LD must stay unique and in sync.
- Verify visual changes by rendering with headless Chromium
  (`/opt/pw-browsers/chromium`) or Playwright; for animation changes,
  measure live (transforms over time), not just single frames.
- Before shipping design/copy changes, run a PATTERN audit alongside
  the size audit: render all six pages and verify each brand device
  is applied uniformly (page-top emphasis on every page, two tabs
  per page, hierarchy ladder h1 > h2 > card title > body, section
  rhythm, eyebrow presence, CTA placement per MASTER). Size-token
  conformance alone has repeatedly missed mapping and pattern gaps.
- Render every new icon or small mark at 5x before shipping it. Two
  marks have shipped as accidental duplicates of each other and one
  read as a settings slider — none of it visible at 21px.
## Standing copy decisions (do not reverse without asking)

These were decided with Amber and have each been reintroduced by a later
brief at least once. A brief that contradicts one is a conflict to raise,
not an instruction to follow silently.

- **Never say "restructuring" (or restructure) about PERQ.** There were
  no layoffs; the real cause is private. The word reads as job cuts and
  makes PERQ look bad. Say when she took ownership, not why. Removed
  2026-11-18, reintroduced by brief the same day, removed again.
  "Building and restructuring marketing functions" survives on Expertise
  as a capability she has, which is not a claim about any employer.
- **No PERQ figure goes up without explicit approval.** The five live
  ones (421%, 2.6x, 119%, 30%, 27%) were approved 2026-11-18 and each
  must keep its period label.
- **PERQ is never named next to a performance figure.** Decided
  2026-12-02. The employment is public: her current role on the
  homepage, the About career timeline, the testimonials from named
  colleagues, and `worksFor` in the JSON-LD all name PERQ and stay.
  The *data* is anonymous: the four approved figures live on
  `/projects/marketing-function-next-stage`, which names no company.
  The named case study was merged into it and `/projects/perq` 301s
  there. Do not reintroduce a figure into a named context.
- **Percentages may be published. Dollar amounts may not.** Decided
  2026-12-02, and it applies to every client, not just PERQ. The one
  exception is the $297 course price, which is her own product.
- **Never describe bookings as ARR.**
- **The private cause of the 2024 budget change is never written down**,
  on the site or in this repo.

- Before shipping design/copy changes, run Impeccable's deterministic
  AI-tell detector over the pages:
  `npx impeccable detect *.html styles.css main.js`
  (58 rules, no API key needed). It does not reach zero: the floor is
  the brand background, the quote marquee and the category chips, all
  deliberate, plus the eight "Related work" kickers on the case study
  panels, which Amber specified ("Include a small 'Related Work'
  eyebrow and a heading such as 'Explore more case studies'"). It sat
  at 85 on 2026-12-10. Watch the delta, not zero. Year ranges use en dashes, not em dashes.

- **Push as soon as a change is done** (Amber, 2026-12-10). She reviews
  on the branch deploy, so work that sits uncommitted is work she
  cannot see, and describing a fix she is not looking at wastes her
  time. Commit and push each fix as it lands rather than batching
  several behind a full verification sweep; run the sweep after, and
  push again if it turns something up.
