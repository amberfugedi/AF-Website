# To do

Open items for amberfugedi.com. Last updated 2026-08-22 (post-audit).

Not served publicly — `_redirects` returns 404 for this file.

---

## 1. Before announcing the site

### Student login is pulled — restore it when the subdomain is back
`learn.amberfugedi.com` returns 502, so all 20 entry points were removed
on 2026-08-22: nav and footer on 11 pages, the Courses hero line, and
the "Already enrolled?" section. Each spot is marked with an HTML
comment; the Courses section is recoverable from git.

- [ ] **Fix the subdomain** — check its DNS/CNAME and the hosting-domain
      assignment.
- [ ] **Restore the links** — `git show d5e3e01^:courses.html` has the
      original section. The nav rule needs no change: the mobile menu's
      bottom pin falls back to `.nav-note` via `:has()` and hands back
      automatically when `.nav-secondary` returns.

### Contact forms
- [x] Form detection enabled in Netlify (2026-08-22).
- [x] Redeployed after enabling, so the build was scanned.
- [ ] **Add an email notification** to amberfugedi@gmail.com. Forms →
      Form notifications → Add notification → Email notification.
      Netlify does not email on submission by default, so until this is
      set the entries collect silently in the Forms tab.
- [ ] **Confirm both forms registered.** The Forms tab should list two:
      `contact` and `course-updates`. There are now TWO course-updates
      forms, on Courses and the course page, sharing one name on purpose
      so they land in a single list. The third was on Services and went
      with the Courses section when that page moved to services only
      (2026-08).
- [ ] **Send one real test** through the contact form and check it
      arrives, since nothing here can reach the live domain.

### Search migration
Redirects, canonicals and the sitemap are done. The rest is dashboard
work only you can do.

- [ ] **Submit the sitemap** in Google Search Console.
- [ ] **Inspect and request indexing** for the homepage, Work,
      Expertise, Services and Courses.
- [ ] **Keep the old redirects in place long-term** — do not tidy them
      out of `_redirects` later.

### Analytics — blocked on you
- [ ] **Add measurement before announcing.** Needs a GA4 or GTM
      container ID; I can install it in the shared head of all 11 pages
      once you have one. Worth tracking: Work views, contact
      submissions, course-interest submissions, and outbound project
      clicks. (Student-login clicks are moot while the links are out.)
- [ ] Then name the tool in `/privacy` — there is an `{{ADJUST}}` marker
      waiting at the "What happens automatically" section.

## 2. Waiting on Amber

### Course launch

The page is built as a sales page but still says Coming soon, because
there is no checkout. When one exists, the switch is small and these
four things go together:

- [x] **Thank-you page built** (2026-08-24). `/thank-you`, noindex,
      not in the sitemap, reachable only by the Stripe redirect. Both
      "Start the course" buttons point at `{{COURSE_ACCESS_URL}}` and
      go nowhere until that value exists.
- [ ] **Course access URL.** Replace the two `{{COURSE_ACCESS_URL}}`
      markers in `thank-you.html`. Blocked on the same 502 as the
      student login above: there is no working course URL to send a
      buyer to.
- [ ] **Point Stripe at the thank-you page.** In the payment link,
      After payment → Redirect customers to a page →
      `https://www.amberfugedi.com/thank-you`.
- [ ] **Checkout URL.** Swap the four `#notify` buttons on
      `course-marketing-foundation.html` (hero, teacher section, final
      band, mobile sticky bar) for the real checkout, change their
      labels to "Start the course", change the nav CTA on that page
      only, and drop the Coming soon chip plus the notify form and its
      FAQ entry. Then do the same on `courses.html` (status chip, hero
      CTA). `services.html` no longer needs a pass — its Courses section
      was replaced by Mentorship and internships in 2026-08.
- [ ] **Refund policy.** `/terms` still says no course is on sale and
      no refund terms exist, so the FAQ has no refund question. Write
      purchase, access and refund terms, then add the question.
- [ ] **schema.org Offer.** Deliberately absent: an Offer tells search
      engines the course is buyable. Add `offers` with price 297, USD
      and availability when checkout opens.
- [ ] **Real Foundation Map screenshots.** The hero preview is an
      honest static representation built only from confirmed outputs,
      and it says "Example plan" on its face. Swap in real captures
      when they exist.
- [ ] **Launch date.** Still unset; the FAQ says so rather than
      inventing one.
- [ ] **`{{ADJUST}}` markers in `services.html`.**
- [ ] **Tools dropped when the list collapsed to four groups** —
      DocuSign, Microsoft Office, PR Newswire, Business Wire, plus the
      SQL editor whose name is still unconfirmed. Decide whether any go
      back in.
- [ ] **The mp3** (`ElevenLabs_Module_4_Earned_Proof.mp3`, in
      `attached_assets/`). Audio can't be processed here — say what it
      is for and it can be handled.
- [ ] **MembersFirst dates** and the **120% vs 129%** discrepancy.
- [ ] **Legal `{{ADJUST}}` markers.** `/privacy` needs a retention
      window if you want a firm one; `/terms` needs the jurisdiction
      confirmed and the registered business name if the practice is an
      entity. Course purchase, access and refund terms must exist
      before checkout opens.
- [ ] **Amethyst Aesthetics case study** — currently a one-line row on
      Projects, which was the call made on 2026-08-22. It is the
      clearest example on the site of the "no idea where to start"
      client the practice is aimed at, so the option stays open. Needs
      what the plan covered and what happened after. A `{{ADJUST}}`
      note sits in `projects.html`.

---

## 1c. Merch shop (/merch, built 2026-12-12)

Unlisted preview: `/merch` is noindex, not in the sitemap, linked from
nowhere. Catalog is read live from the Printify "AF" shop (id 30109143,
custom integration). Checkout is Stripe Checkout opened by a Netlify
Function; a second function takes Stripe's webhook and creates the
Printify order. A third, `shop-publish` (scheduled, every ten minutes),
reports each publish back to Printify: Printify locks a published
product against edits until the store confirms it, and this store had
no code to confirm, so every product sat locked (found 2026-12-13).
Netlify → Functions → shop-publish → Run now runs it at once. Code: `netlify/functions/shop-*.mjs`, `netlify/lib/shop.mjs`,
`merch.html`, `shop.js`, the `shop-*` block at the end of `styles.css`.

Decisions (Amber, 2026-12-12): automatic order flow; unlisted preview
first; live orders go **straight to production**; one flat US shipping
rate per order. The course keeps its payment link; the merch webhook
ignores any session without `metadata.kind = merch`.

### Set up (Amber, in the dashboards)

- [ ] **Printify API token.** Printify → My account → Connections →
      Generate token (scopes: shops, products, orders). Netlify env var
      `PRINTIFY_API_TOKEN`.
- [ ] **Stripe keys.** Netlify env vars `STRIPE_SECRET_KEY` (sk_live_…)
      and `STRIPE_SECRET_KEY_TEST` (sk_test_…). A restricted key works:
      Checkout Sessions write, PaymentIntents write.
- [ ] **Stripe webhook, test mode.** Developers → Webhooks → Add endpoint
      `https://www.amberfugedi.com/api/shop/webhook`, event
      `checkout.session.completed` (and `checkout.session.async_payment_succeeded`).
      Copy its signing secret into `STRIPE_WEBHOOK_SECRET_TEST`.
- [ ] **Stripe webhook, live mode.** Same URL and events; secret into
      `STRIPE_WEBHOOK_SECRET`.
- [ ] `SHOP_MODE` = `test` until the rehearsal passes, then `live`.
- [ ] `SHOP_SHIPPING_CENTS` — flat US rate in cents. Defaults to 800 ($8).
      Printify's own standard US rate for a hoodie is close to that on
      one item; check it against the heaviest likely order.
- [ ] **Sales tax (Stripe Tax).** Code is ready (2026-12-12): prices and
      shipping are tax-exclusive, clothing is coded `txcd_30011000`,
      mugs `txcd_99999999`, shipping `txcd_92010001`. In Stripe → Tax:
      set the origin address (CT), add the Connecticut registration
      and any others your accountant names, then set
      `SHOP_AUTOMATIC_TAX=1` in Netlify. Leave it unset until the
      registration exists, or Checkout will refuse to open. Clothing
      codes rely on the Printify tags (t-shirt, hoodie, crewneck,
      sweatshirt, beanie); a new product type needs its tag in
      `CLOTHING` in `shop-checkout.mjs`.
- [ ] Resale certificate with Printify, so Printify does not also
      charge you sales tax on the cost of each order.
- [ ] **Discount codes.** On (2026-12-12). Create them in Stripe →
      Product catalog → Coupons, then add a promotion code (the word
      customers type). Test mode and live mode have separate codes.
- [ ] Stripe → Settings → Customer emails → turn on "Successful
      payments" so buyers get a receipt.
- [ ] Printify billing method on file, or live orders will sit unpaid
      in Printify instead of printing.

### Rehearse in test mode

- [ ] Open `/merch` on the deploy. Badge reads "Stripe test mode".
- [ ] Add two items, check out with 4242 4242 4242 4242, a real US
      address format, a test email.
- [ ] Land back on `/merch` with "Order placed." and an empty bag.
- [ ] In Printify → Orders, a **"TEST Stripe …"** order is on hold. Test
      orders are never sent to production. Delete it.
- [ ] Netlify → Functions → shop-webhook log shows the order id.

### Before it goes public

- [ ] **Products are locked in Printify** (found 2026-12-12). The AF shop
      is a custom integration: on publish, Printify locks a product until
      the store confirms the listing, and nothing confirms it yet, so
      the products cannot be edited (API or dashboard). Decide how to
      confirm: by hand per product, or let the site do it (each listing's
      address would be `/merch/<slug>`).
- [x] Cap, tote and mirror were never locked: renamed and described
      2026-12-12 (cap → "embroidered eyes cap", tote → "eyes tote bag",
      tote and mirror now say "printed"). Their addresses moved to
      `/merch/embroidered-eyes-cap` and `/merch/eyes-tote-bag`.
- [x] The nine locked products were re-created in Printify (new ids,
      unlocked, new prices) around 03:25 UTC 2026-12-12. Renamed and
      re-described the same day: every description now says printed or
      embroidered. `VIEW` in `shop.js` points at the new ids; if a
      product is re-created again, update its id there.
- [x] Lifestyle photos for all twelve (2026-12-12), in `merch-photos/`,
      mapped in `PHOTO` in `shop.js` (product id → file and the one
      color it shows). Nine are the exact Printify render cut out and
      placed in a Recraft-generated scene. The two beanies and the mirror
      had only flat drawings, so their whole photo is generated, with the
      real wordmark artwork laid over the lid or cuff: close, not a photo
      of the product. Replace those three with real photos when samples
      arrive.
- [x] People in the photos (2026-12-12). The crewneck, both tees, the
      tote and the cap lead with Printify's own on-model shots, which
      exist in every color (`MODEL` in `shop.js`). The hoodies, beanies,
      mugs and mirror lead with AI photos of people (Recraft image edit
      from the Printify render). Wherever the model changed the
      lettering, the real wordmark was laid back on: as stitched thread
      on the beanies, as print on the hoodie and almond mug. The earlier
      scene is now each one's second photo (`-2.webp`). These people do
      not exist: swap in photos of real customers or samples once you
      have them.
- [x] Embroidery shows as thread: satin texture and raised edges on the
      beanie, cap and crewneck photos. Printify's own beanie views are
      flat drawings; they now sit behind the photos.
- [x] A woman and a man in every color (2026-12-12). Every lifestyle
      photo has a person in it, and each color has two: a woman and a
      man of different races (Black, East Asian, South Asian, Latina
      and Latino, white), `<file>-<color-slug>-<w|m>.webp`, in the
      order `PHOTO.order` gives; the second shows on card hover. Each
      is a Recraft edit (person swapped, garment recolored, lettering
      removed), then the real artwork laid back on in the thread or ink
      Printify uses for that color: stitched (satin lines, raised edge,
      shadow) on everything embroidered, printed on the hoodies, and
      the mug's own color on the two-tone mug. The almond mug's line
      now sits on the mug; it used to run off its edge. The still lifes
      and flat-lays are gone. The two tees and the tote use Printify's
      own on-model shots, a woman and a man (`MODEL`), and every product
      keeps Printify's plain views after the photos. These are
      AI-generated people: replace them with real photos when there are
      some.
- [x] Lifestyle placements match the Printify product (2026-12-13).
      Amber's rule: Printify's mockup is what gets made, so a photo copies
      its size and position, measured on the mockup as a share of the
      garment, and centres the art on the wearer (over the nose on a
      hat, which wraps it round a turned head). Measured ratios:
      cuff beanie text 32% of the hat's width, wool 50%, fisherman 59%,
      each centred in the cuff; cap eyes 37% of the crown's width,
      their middle 65% of the way from crown top to brim seam;
      crewneck text 19% of shoulder width, its middle 31% of shoulder
      width below the neckline; logo hoodie 32%, 25% below the hood's
      V; look-back eyes 52.5% of the width across the shoulder corners,
      their top 10% of that width below the shoulder line, which sets
      them either side of the hood's tip. Measure caps to the brim
      seam, not the brim's edge, and cuffs from the fold to the edge
      over the forehead. A generated hood much bigger than the real one
      cannot carry the print where Printify puts it: regenerate the
      photo. Any new photo, or a placement change in Printify,
      re-measures these. Audit 2026-12-13 measured every photo against
      the mockups and corrected six.
      Mugs and the mirror copy Printify's views the same way: the
      two-tone wordmark 66% of the body tall, the almond wordmark 47%
      down the body with af. below it, the mirror art filling the lid.
- [x] Graphic hoodie photos (2026-12-14). The six made you look. graphic
      hoodies lead with a back view, one scene per color (18 photos,
      `<design>-hoodie-<color>-<w|m>.webp`). Each starts from Printify's
      own on-model back shot, so the print is pixel for pixel what
      Printify renders: Recraft replaces the studio backdrop, then the
      original person is cut out and laid back over the new scene,
      because Recraft's background swap redraws the artwork. If a
      design or placement changes in Printify, redo these from the new
      mockups. These are AI scenes around Printify's models: replace
      them with real photos when there are some. Cards and galleries
      for these hoodies and the six graphic crewnecks open on the back
      (`VIEW`), since their fronts carry only a small af.
- [x] One person per color, each in their own scene (2026-12-13).
      Amber chose this over both people in every color: a product's
      colors are split between a woman and a man of different races,
      so paging through colors never repeats a backdrop. One-color
      products (almond mug, fisherman beanie, pocket mirror) show two
      people in two scenes. The mirror shows two women. Who wears which
      color is `PHOTO[...].colors` in `shop.js`. Garment colors were
      checked against Printify's mockup and corrected where they
      drifted (crewneck, cap, hoodies, cuff beanie).
- [x] Shop images load through Netlify's image CDN (`netlify.toml`,
      `px()` in `shop.js`): Printify sends mockups uncached. Printify
      renders a mockup the first time it is asked for (5-15s); if a
      product is edited in Printify, open each color once to warm it.

- [x] Policy decided 2026-12-12: all sales final, no returns or refunds.
      Shown on the bag page, the product pages and above Stripe's Pay
      button. Damaged or misprinted pieces are replaced if reported
      within 30 days of delivery (Printify's own claim window); confirm
      that exception. The "How it ships" sections are gone.
- [ ] Add the merch sale terms to `/terms` (final sale, the damaged or
      misprinted exception, US shipping only).
- [x] Collections: a collection is a Printify tag plus one line in
      `COLLECTIONS` in `shop.js` (key, name, tag, one-line idea). The
      /merch header speaks for the whole shop; each collection gets its
      own heading and line. With two or more, a Collection filter and
      "Only this collection" links appear; `/merch?collection=<key>`
      links straight to one (use it in a campaign's links). Product
      pages take their title and breadcrumb from their collection.
- [x] Size guide (2026-12-12): every garment is unisex (Comfort Colors
      1566 and 1717, Lane Seven hoodie). The Size label says "(unisex)",
      and a Size guide under it gives fit advice for women's sizes plus
      a measurement table (`GARMENT` and `SIZES` in `shop.js`, from the
      providers' charts). A new garment needs its rows added there. The
      size-chart image is no longer in the gallery.
- [x] Two-tone mug lettering matches the mug color (2026-12-12):
      burgundy on Maroon, near-black on Black, deep blue (#1F5E96) on
      Light Blue, pink (#B04E62) on Pink. One product, four print areas
      in Printify, one artwork file per color. The two Black-mug photos
      were recolored to match.
- [x] Shop copy approved by Amber 2026-12-12: the /merch lede ("Each
      collection is a small campaign with its own idea. Every piece is
      printed or embroidered to order and shipped anywhere in the US.")
      and the made you look. line ("A pair of eyes on everything, and a
      second look wherever you wear it."). Merch speaks to anyone; do not
      aim it at marketers only.
- [ ] `/privacy`: say that shipping name, address, email and phone go
      to Stripe and Printify to fulfil the order.
- [ ] Remove the "Preview · not public" badge (`shop.js`, end of file),
      drop the robots noindex in `merch.html`, add
      `/merch` to the nav Shop menu and footer Shop column on every page, and to `sitemap.xml`.
- [ ] Bare `/shop` 404s; decide later whether it becomes a hub for
      courses and merch or redirects. `/merch` lists every visible
      Printify product, so new products appear on their own. A second
      collection is a section on `/merch` first; it gets its own
      `/merch/<slug>` page only if it needs a launch page of its own
      (checkout already accepts that path).

---

## 1b. Opening the course for sale

The course page is BUILT to sell and SHIPPED as a waitlist. Nothing about
it is public yet. `?buy=1` on either course page turns on the purchase
state for that browser session so the whole flow can be tested on the
live domain; `?buy=0` turns it back off. A "Purchase preview · not
public" badge shows whenever it is on, so the state is never in doubt.

The switch is entirely CSS, driven by `data-sale` on `<html>`. With
scripting off, or for a crawler, the page is the waitlist. Structured
data says `PreOrder`, which is the public truth.

### Deploying this is safe before launch

Measured, not assumed. Rendered the public (waitlist) state of the course
page before and after this work and compared the visible text node by
node: **it loses nothing and gains nothing.** One line, "Built to be used,
not just watched.", moved from below the email form to above it. Title,
meta description, canonical and robots are untouched. No new visible link
appears anywhere. The only public addition on the whole site is the
purchase terms on `/terms`, which that page's old copy promised would be
published before anything could be bought.

Structured data gains an `offers` block saying `PreOrder`, which is the
honest public statement for a course that is not on sale yet.

**One caveat worth knowing.** The Stripe URL is in the page source five
times, hidden by CSS rather than absent. Someone who views source could
find it and buy before launch, and the webhook would grant them access, so
they would get what they paid for. The clean mitigation is to leave the
payment link **deactivated in Stripe** until launch day and switch it on
for the few minutes it takes to run the test purchase. Then the
source-visible URL cannot take money from anyone, including a curious
developer.

### Test it before flipping anything

- [ ] `/courses/build-your-marketing-foundation?buy=1` — the hero, the
      "Who's teaching it" CTA, the purchase box and the closing band all
      go to Stripe, the "not open yet" line is gone, and the email
      capture has dropped to an outline button under a hairline.
#### Rehearse the whole purchase in Stripe test mode, for free

An earlier note here said test mode would not exercise the webhook. **That
was wrong.** Stripe test mode fires webhooks normally, to endpoints
registered in test mode, which are kept separate from live ones. Register
the same endpoint there and the entire chain is rehearsable at no cost.

- [ ] In Stripe, switch to **Test mode**, and create a test payment link:
      same product, $297, `metadata.course_id = foundation`, success URL
      `https://www.amberfugedi.com/thank-you`.
- [ ] Still in Test mode, add a webhook endpoint pointing at the **same
      URL as live**, subscribed to the same events.
- [ ] **Check the endpoint accepts a test-mode signature.** Test mode has
      its own signing secret. A handler that only knows the live secret
      will reject every test event as invalid, which looks exactly like a
      broken webhook and is not one. This is the step most likely to
      waste an afternoon.
- [ ] Paste the test link into `data-pay-test` on `<html>` in
      `course-marketing-foundation.html` and `courses.html`, replacing
      `{{STRIPE_TEST_LINK}}`. One attribute per page.
- [ ] Deploy, then open
      `/courses/build-your-marketing-foundation?buy=test`. The badge
      should read "Test mode · card 4242 4242 4242 4242". If it reads
      "Test link not set" the buttons are deliberately disabled and the
      attribute still holds the placeholder.
- [ ] Pay with `4242 4242 4242 4242`, any future expiry, any CVC, any
      postcode. **Use a dedicated test email**, because a successful test
      payment creates a real account at the academy.
- [ ] Confirm you land on `/thank-you`, the webhook granted access to
      that email, and "Start the course" signs in and opens module one.
- [ ] Delete the test account afterwards, and clear `data-pay-test` back
      to the placeholder before launch so the test path cannot be used
      against a stale link.

A real-card purchase is only needed if the live and test webhook paths
differ. Stripe does not return the processing fee on a refund, so a live
rehearsal costs about $9 that a test rehearsal does not.
- [ ] `/thank-you` is already live, noindex, and linked from nowhere, so
      you can open it directly to check the copy.

### Must be true before it goes public

- [ ] **The course is not on `learn.amberfugedi.com` yet** (Amber,
      2026-10-21). That is the whole reason "Start the course" lands on a
      broken page. Nothing on this site needs changing: the link is
      correct and will work the moment the course is deployed there.

      When it is deployed, the site expects this contract. It is easier
      to build the academy to match than to change five links here:

      - [ ] `https://learn.amberfugedi.com/login` is the sign-in route.
            If the real path differs, say so and it is a one-line fix in
            `thank-you.html` instead.
      - [ ] `?purchased=1` makes the login acknowledge the payment rather
            than showing a bare sign-in form to someone who has just
            paid.
      - [ ] `?next=/foundation` sends them into the course after sign-in,
            landing on module one.
      - [ ] Access is granted against the email used at checkout, by the
            webhook, with no manual step.

      Until it serves, **do not flip `data-sale` to `open`.** Taking $297
      with no delivery is worse than a dead nav link.

- [ ] **Stripe payment link success URL** set to
      `https://www.amberfugedi.com/thank-you`. Without it buyers land on
      Stripe's generic receipt and never reach either site, and every fix
      on `thank-you.html` is wasted.
- [x] **Purchase terms published in `/terms`** (2026-10-20). What you are
      buying, how long access lasts, refunds, where she sells, and who to
      contact. Amber's call: **no refunds, all sales final.**
- [x] **Refund question in the course FAQ.** It occupies the same slot as
      "When does it open?", each showing in the one sale state where it
      is the question a reader actually has.
- [x] **Country restriction: not needed** (2026-10-20). Amber chose to
      grant the 14-day cancellation right to EU and UK buyers rather than
      restrict where she sells, so the link stays worldwide and the terms
      match it. Refunds inside 14 days are issued from the Stripe
      dashboard, and access is revoked at the academy by hand.

### The flip itself

- [ ] `data-sale="wait"` → `"open"` on `<html>` in
      `course-marketing-foundation.html` and `courses.html`. That is the
      whole switch, and it is deliberately symmetric: `?buy=0` still
      previews the waitlist afterwards, which is how you roll back
      without a deploy.
- [ ] `"availability"` `PreOrder` → `InStock` in the Course JSON-LD on
      both pages.
- [ ] Restore the academy links, which is item 1 above and a separate job.

---

### Concept case study has no approved result

The marketing command center row on `/projects` ends on "what's next"
because the brief left the result placeholder unfilled and said to omit
the section in that case. One approved range or percentage turns it into
a closing line. `plans/concept-marketing-command-center.md` also holds
the 502-word long-form version if the page is ever wanted at full length.

## 2b. Quotes to ask for

The site carries 10 voices across 20 placements. These are the gaps, and
all of them need asking rather than re-cutting what is already here.

### Samm Serfass — needs consent before it can be used

Samm posted this in PERQ's internal recognition tool, not on LinkedIn:

> "Thanks for the team culture you've created in our little neck of the
> woods. Love how we genuinely get to grow and take ownership of our
> work, but you're always right there with support the second we need it.
> Not an easy balance to strike and appreciate you for it!"

It is the second-strongest thing anyone has said about how Amber leads a
team, and the only voice besides Elmarie's on that claim. **It cannot go
on the site as it stands.** Samm wrote it inside a workplace tool, to
Amber, with no expectation of it becoming marketing, and it is internal
PERQ content on a personal consulting site.

- [ ] **Ask Samm to post it as a LinkedIn recommendation**, or to confirm
      in writing that Amber can quote it with her name. She has already
      written the words; this is a five-minute ask and it turns private
      praise into a public, attributable, consented testimonial.
- [ ] Once consented: Fractional leadership is the home. Its
      "team development" claim currently rests on Elmarie alone.

### John D.'s quote is now unused

The home page went from five quotes to three on 2026-09-15. Stephanie
Sellstrom still appears on About, but John D. now appears nowhere.

> "You could not hope for a better marketing professional at your side."
> — John D., Graphic Designer

It is the only quote on the site with no company and no specific claim,
which is why it was the one cut. Two options, both Amber's call:

- [ ] Add it to About's marquee, which is the fuller set, or
- [ ] Retire it. It is in git either way.

### Still missing

- [ ] **Robert James Restoration** — nine years, the longest relationship
      on the site, and no voice at all.
- [ ] **A workflow or AI client** — Workflow and AI has the slot
      ("This comes from doing the work") and nothing to put in it. An
      unrelated quote there would be worse than an empty section.
- [ ] **A stakeholder at PERQ or Scan-Optics** — both have colleagues
      speaking to character. Neither has anyone speaking to what changed
      in the business.

---

## 3. Assets

- [ ] **`amber-how-i-work.webp` needs a larger export.** 1222px against
      1350 needed at 2×, so it renders at 0.91× and softens slightly.
- [ ] **Clean SVGs for Constant Contact, Storylane and Wrike.**
- [ ] **Orphaned assets, roughly 592KB.** Audit and remove.
- [ ] **`undefined/` directory** in the repo root, holding a stray
      `proj-rm.png`. Junk from a bad command — safe to delete.

---

## 3b. Deferred until after launch

- [ ] **Page-specific social images** for Work and the individual
      course. The shared 2400x1260 asset is strong and correctly sized,
      so this is polish, not a blocker.

## 4. Known issues, none blocking

- [ ] **`Build Your Marketing Foundation` does not link** — it is a plain
      `<div class="bld-item">` in `#builds` even though its sales page
      exists. Should be an `<a href="/courses/marketing-foundation">`,
      like the four external rows. The section's rule is now: if you can
      click through to it, it links; if you can't, it expands.
- [ ] **The rest of the build rows have no detail yet** — the `.bld-d`
      expandable pattern is shipped on two rows: Marketing command center
      (video plus three columns) and The Log (video only, because its
      teaser carries its own copy). Content Engine, Messaging Agent, AI
      Sales Assistant and Digital Template Shop can follow once the facts
      are ready. Each needs the problem, what was built, and a result.
- [ ] **The Log has no written case study, only the teaser** — deliberate
      for now. If one is wanted beside the video, the problem it solves
      and a result have to come from Amber; the teaser states features and
      the stack but neither of those.
- [ ] **Horizontal overflow on the homepage at 1024px** — about 40px,
      from the aura and the quote marquee. Clipped by
      `overflow-x: hidden`, so it does not show, but it is real.
- [ ] **Projects page title and h1 say "Projects" while the nav says
      "Work".**
- [ ] **Services has three butter tabs** where every other page has two.
- [ ] **Dead CSS** — `.hw-quote` / `.hw-quote-under`, `.hw-kicker`, and
      `.proofs` / `.proof` / `.pr-head` / `.pr-proof` / `.pr-copy`. All
      zero instances.
- [ ] **Dead JS branch** — the `[data-gallery]` path in `collect()` in
      `main.js`. No element on the site carries that attribute, so the
      branch never runs.

---

## 5. Decided, recorded so it is not re-litigated

- **One sales page per course, lessons never live in this repo**
  (recorded 2026-10-21, pattern since launch). Asked and answered:

  | What | Where | In this repo |
  |---|---|---|
  | Courses hub | `courses.html` -> `/courses` | Yes, one page, all cards |
  | A course's sales page | `course-<slug>.html` -> `/courses/<slug>` | Yes, one per course |
  | Lessons, audio, Foundation Map | `learn.amberfugedi.com` | **No** |

  So each course gets its own HTML, but only its sales page. The hub is
  already built for more than one: `.crs-grid` is
  `repeat(auto-fill, minmax(300px, 1fr))`, chosen so a second and third
  card drop in with no redesign, and MASTER records it was verified by
  cloning the card to three.

  **Adding course number two** is four edits and no new design:
  a `<li class="crs-card">` in `courses.html`; a new
  `course-<slug>.html` cloned from the Foundation page; two lines in
  `_redirects` (the `301!` from the `.html` path and the `200` rewrite
  to the clean URL); and a `<url>` block in `sitemap.xml`. Give it its
  own title, meta description, OG tags and `Course` JSON-LD, since those
  must stay unique per page.

- **Checkout links out to Stripe, it is not embedded** (2026-10-21,
  Amber). The deciding factor is not conversion, it is that this site has
  zero cookies, zero third-party embeds and therefore needs no consent
  banner, which was a deliberate outcome of the compliance pass. Both
  embed routes load Stripe.js, which sets first-party fraud-detection
  cookies on amberfugedi.com and very likely ends that position.

  Worth knowing if it comes up again: Stripe's buy button and pricing
  table embed the BUTTON, not the payment form, so clicking still goes
  to Stripe. They give up the cookie position without removing the
  redirect, which is the worst of the three. A genuine on-page payment
  form needs a server to create the Checkout Session, meaning Netlify
  Functions and the Stripe secret key in env vars, on a site whose
  defining property is no build step and no backend.

  Stripe's hosted checkout carries Apple Pay, Google Pay and Link, and
  checkout.stripe.com is a domain buyers already trust. For a considered
  $297 purchase the redirect costs very little.

- **Test with the real fonts loaded** (2026-08-22). Headless renders had
  been blocking fonts.googleapis.com, so Chromium substituted a serif
  with narrower metrics than Newsreader. A highlight that measured safe
  down to 375px actually broke at 402px on a real phone. Google Fonts
  CSS is reachable from the dev environment; fetch the woff/ttf once and
  serve them through a Playwright route rather than aborting the request.

- **Keep .tab-em phrases to one or two words** (2026-08-22). It is an
  inline-block, so a phrase that stops fitting does not split into two
  marks — the box grows two lines tall and the pseudo-tabs stretch into
  one solid banner. Measured with real Newsreader: 22 characters banners
  at every width up to 402px; 15 and under hold one line down to 320.
  Counting getClientRects() does NOT detect this — an inline-block
  always reports one rect. Compare the tab's height to the line-height.


- **All asset and internal references are root-relative** (2026-08-22).
  Relative paths resolve correctly from a one-level clean URL but break
  from any trailing-slash form, which is what once shipped the course
  page unstyled. Keep new references starting with `/`.

- **Active clients are not identified anywhere on the site** (2026-08-22).
  Durations and depth stay; present-tense status markers were removed.
  A reader who cross-references the About timeline against the case
  study durations could still infer currency. Closing that gap fully
  would mean dropping the year ranges or anonymising the two named case
  studies, and neither was judged worth the loss of credibility.

---

## Work restructure, 2026-11-20

`/projects` is a hub of previews; ten case studies live at
`/projects/<slug>`. Open items from that change:

- [ ] **The two anonymized case studies have no outcome.** Each carries
      a visible `{{OUTCOME}}` marker. A figure here has to survive being
      read next to the named PERQ page three rows above it on the hub,
      so it cannot repeat those figures or carry a date, a market detail
      or a promotion. Amber decides whether there is one worth adding,
      or whether the pages stay qualitative.
- [ ] **Robert James Restoration is a thin page** — 42 words and three
      website screenshots. It got a page because the brief listed it.
      What would fill it honestly: what the brand work covered, and what
      the business can do now that it could not before.
- [ ] **Amethyst Aesthetics** is still a `{{ADJUST}}` row on the hub and
      is the strongest candidate for the next case study page.
- [ ] **The AI-assisted applications showcase has no page** and should
      not get one unless there is verified detail beyond the one-line
      descriptions. Three employer- and client-owned applications,
      described at the level of what they do.

---

## MembersFirst: the mockup is SUPERSEDED (2026-12-10)

The 2026-11-20 draft at `mockups/membersfirst-case-study.html` was built
around the credit union's reported figures and has never been published,
because the figures were never approved and parts of the reporting do
not reconcile. Amber's 2026-12-10 brief changes the premise rather than
the data: the case study is now about **strategic marketing leadership
with an external agency carrying execution**, and it is explicit that
"the final case study should not depend on questionable metrics to feel
credible".

So `/projects/membersfirst-credit-union` was rewritten from
`tools/gen/build.py` with **no client performance figures at all**, and
the mockup is now a second, contradicting MembersFirst case study. It
describes the engagement as though she ran the paid media herself and it
never mentions the agency. **Do not move it live.** Keep it only for the
data analysis in it, or delete it once Amber has what she needs from it.

- [ ] **Decide what happens to the mockup.** Keep as the data working
      file, or delete.

### Figures held back, pending validation and permission

None of these is on the live site. Each needs a source, a definition, a
reporting period, a comparison period, and Amber's permission before it
can go up:

- [ ] **329% HELOC application growth** (second half 2025 against the
      first). The 2025 monthly rows total 148 while the year-to-date
      column reports 142, and February is unreported.
- [ ] **239 signed loans from Google and website sources** through
      November 2026, across four products. Google and website
      attribution are combined and cannot be separated; signed loans
      cannot be matched to applications from the same period; the loans
      are not verified as uniquely marketing-sourced.
- [ ] **43 membership applications**, January and February 2026. Two
      consecutive months is not a trend, and January is a quiet month.
- [ ] **Product share of signed loans** (41 / 39 / 14 / 7). Depends on
      the same combined attribution.
- [ ] **Improved advertising performance and loan conversion rates.**
      This claim WAS live on the case study and is now removed, per the
      brief. Some campaign rates in the workbook appear to have been
      summed rather than recalculated.
- [ ] **Anything cost-based**: ad spend, budget, cost per acquisition,
      ROI, funded-loan revenue. Budget records are incomplete across
      periods, and dollar amounts do not publish for any client.
- [ ] **SEO**: roughly 45 URLs in the strategy, plus keyword ranking
      history. Worth validating as a scope figure rather than a result.

### Still open on MembersFirst

- [ ] **Confirm the eight-year date range.** About says the consulting
      practice started in 2017 with Robert James Restoration and added
      MembersFirst the year after, which makes 2018 to 2026. "Eight
      years" is on five pages. It is self-consistent and already public,
      so it stays, but it has never been confirmed.
- [ ] **Confirm the agency may be described at all**, even unnamed. The
      case study, the hub preview, the homepage card, Expertise and the
      Fractional Leadership page now all refer to "an external agency".
      The agency is not named anywhere, per the brief.
- [ ] **The workbook itself is not in this repo.** `MembersFirst
      Projects & Analytics.xlsx` was referenced in the brief but never
      landed here, so the figures above are quoted from the brief and
      from the 2026-11-20 draft, not read from the source.

---

## MembersFirst case study, awaiting approval (2026-11-20, superseded)

The full case study is built at `mockups/membersfirst-case-study.html`.
It is not deployed: `/mockups/*` is forced to 404 and disallowed in
robots.txt, so none of the client figures are reachable. Moving it live
is a file rename plus a hub preview edit; the route, the canonical and
the sitemap entry for `/projects/membersfirst-credit-union` already
exist.

- [ ] **Confirm permission to publish client results at all.** The page
      now carries no client volumes: percentages, shares and relative
      bars only (Amber, 2026-11-20: "we can just use growth number
      percents", then "drop the monthly numbers too"). The only growth
      percentage the data supports is the 329% for HELOC applications.
- [ ] **Prior-period figures, if they exist.** Signed loans by product
      have no baseline in the reporting, and the member applications
      are two consecutive months, so neither can become a growth
      percentage without more data. If 2025 signed loans or 2024 member
      applications exist, the band gets a second and third real figure.
- [ ] **Confirm the engagement timeline and scope.** The page does not
      claim the work caused the reported change, and it cannot until the
      dates line up with the reporting periods.
- [ ] **Reconcile the reporting**, or decide to publish with the source
      note as written. Known gaps: the 2025 HELOC year-to-date column
      reports 142 against 148 in the monthly rows; the 2025 home loan
      year-to-date does not reconcile either; several months are blank;
      Google and website sources are combined; paid and organic cannot
      be separated; signed loans cannot be matched to applications from
      the same period.
- [ ] **Decide whether the Content Engine keeps its own row** on the
      Work hub once this page describes it. The naming canon says that
      row drops the client name; the case study names the client, which
      is consistent, but the two should not say the same thing twice.
- [ ] On approval, move the draft's inline CSS into `styles.css` under
      an `mf-*` block and delete the draft banner.

## Open from the case study design pass (2026-11-20)

- [ ] **Client case pages now show one artifact inline** rather than
      only offering the lightbox link. That softens the July 2026
      decision, which was made when all six cases shared one page.
      Amber to confirm, or it reverts to link-only.
- [ ] **The two anonymized case studies still carry `{{OUTCOME}}`.**
