/* Amber Fugedi — shared behavior for all pages. */
(function () {
  "use strict";

  /* ---------- Web fonts ----------
     The head carries <link rel="preload" as="style"> for the Google
     Fonts CSS and then the same URL as a stylesheet at media="print",
     so it downloads without blocking render and applies only once it
     is switched to all. That switch used to be an inline
     onload="this.media='all'" on every one of the 29 pages, which is
     an inline event handler and the reason a Content-Security-Policy
     could not have script-src 'self'. Same job, same file, no inline
     code (2026-12-23).

     Running here rather than earlier costs nothing measurable: the
     preload above it has already fetched the CSS at high priority, so
     this is a style recalc on a file the browser is holding, not a
     network wait. The <noscript> copy in the head still covers a
     reader with JavaScript off. First statement in the file so it
     happens before any of the work below. */
  var fontCss = document.querySelector('link[data-font-css]');
  if (fontCss) fontCss.media = "all";

  var reducedMotion = window.matchMedia("(prefers-reduced-motion: reduce)").matches;

  /* ---------- Living aura ----------
     The CSS keyframes handle the slow drift; here each cloud also
     eases toward the cursor at its own rate (parallax), so the
     light visibly follows the mouse. Uses the CSS `translate`
     property, which composes with the keyframes' `transform`
     instead of overriding it. Static under reduced motion or on
     touch-only devices. */
  var aura = document.querySelector(".aura");
  var finePointer = window.matchMedia("(pointer: fine)").matches;
  if (aura && !reducedMotion && window.CSS && CSS.supports("translate", "0px")) {
    var blobs = Array.prototype.slice.call(aura.querySelectorAll(".aura-blob"));
    /* Cursor depths (max px offset at viewport edge) and scroll
       depths (fraction of scroll distance). Different rates per
       cloud make the layer read as 3D space. */
    var DEPTHS = [90, 150, 220];
    var SCROLL_DEPTHS = [0.04, 0.07, 0.11];
    /* Cap the scroll recession: early-scroll parallax stays, but the
       clouds never drift fully off the top of long pages. */
    var SCROLL_MAX = [90, 150, 210];
    /* Focus stages: as the page's ideas sharpen, the clouds drift
       gently forward (right and up) — momentum, not decoration.
       Indexed by stage; scaled per cloud depth in frame(). */
    var STAGE_BIAS = [[0, 0], [30, -12], [58, -24], [88, -36]];
    var auraStage = 0;
    var cur = blobs.map(function () { return { x: 0, y: 0 }; });
    var targetX = 0, targetY = 0, targetScroll = 0, rafId = null;

    var frame = function () {
      var settled = true;
      blobs.forEach(function (blob, i) {
        var depthScale = (i % 3 + 1) / 3;
        var tx = targetX * DEPTHS[i % 3] + STAGE_BIAS[auraStage][0] * depthScale;
        var ty = targetY * DEPTHS[i % 3] + STAGE_BIAS[auraStage][1] * depthScale -
                 Math.min(targetScroll * SCROLL_DEPTHS[i % 3], SCROLL_MAX[i % 3]);
        cur[i].x += (tx - cur[i].x) * 0.055;
        cur[i].y += (ty - cur[i].y) * 0.055;
        blob.style.translate = cur[i].x.toFixed(2) + "px " + cur[i].y.toFixed(2) + "px";
        if (Math.abs(tx - cur[i].x) > 0.2 || Math.abs(ty - cur[i].y) > 0.2) settled = false;
      });
      rafId = settled ? null : requestAnimationFrame(frame);
    };
    var wake = function () { if (rafId === null) rafId = requestAnimationFrame(frame); };

    if (finePointer) {
      window.addEventListener("mousemove", function (e) {
        /* -0.5..0.5 from viewport center */
        targetX = e.clientX / window.innerWidth - 0.5;
        targetY = e.clientY / window.innerHeight - 0.5;
        wake();
      }, { passive: true });
    } else if ("DeviceOrientationEvent" in window &&
               typeof DeviceOrientationEvent.requestPermission !== "function") {
      /* Touch devices: the clouds lean with the phone instead of the
         cursor. First reading calibrates neutral so any comfortable
         holding angle is "center". iOS is skipped on purpose — its
         permission prompt needs a user gesture, and an aura isn't
         worth a dialog. */
      var baseBeta = null;
      window.addEventListener("deviceorientation", function (e) {
        if (e.beta === null || e.gamma === null) return;
        if (baseBeta === null) baseBeta = e.beta;
        targetX = Math.max(-0.5, Math.min(0.5, e.gamma / 60));
        targetY = Math.max(-0.5, Math.min(0.5, (e.beta - baseBeta) / 60));
        wake();
      }, { passive: true });
    }
    var setAuraStage = function (n) {
      if (n === auraStage) return;
      auraStage = n;
      document.body.setAttribute("data-aura-stage", String(n));
      wake();
    };
    /* Home: sections mark the idea's progress from diffuse to focused.
       Sub-pages: a simple two-step (diffuse at the top, focused after
       the first screen). */
    if (document.body.classList.contains("page-home") && "IntersectionObserver" in window) {
      var stageMap = [
        [".hero", 0],
        ["section[aria-labelledby='problem-title']", 1],
        ["section[aria-labelledby='work-title']", 1],
        ["section[aria-labelledby='why-title']", 2],
        ["section[aria-labelledby='offers-title']", 2],
        ["section[aria-labelledby='quotes-title']", 3],
        ["section[aria-labelledby='about-title']", 3],
        [".cta-band-wrap", 3]
      ];
      var stageFor = new Map();
      var stageObserver = new IntersectionObserver(function (entries) {
        entries.forEach(function (entry) {
          if (entry.isIntersecting) setAuraStage(stageFor.get(entry.target));
        });
      }, { rootMargin: "-45% 0px -45% 0px" });
      stageMap.forEach(function (pair) {
        var el = document.querySelector(pair[0]);
        if (el) { stageFor.set(el, pair[1]); stageObserver.observe(el); }
      });
    }
    window.addEventListener("scroll", function () {
      targetScroll = window.scrollY;
      if (!document.body.classList.contains("page-home")) {
        setAuraStage(window.scrollY > 360 ? 2 : 0);
      }
      wake();
    }, { passive: true });
    targetScroll = window.scrollY;
    wake();
  }

  /* ---------- Hero depth plane: scroll parallax + mouse tilt ----------
     The hero foreground scrolls slower than the page (and fades as it
     leaves), and on fine pointers the whole content plane tilts a
     couple of degrees against the cursor — opposite the aura clouds,
     which follow it — so foreground and background separate in depth. */
  var heroContent = document.querySelector(".hero-content");
  if (heroContent && !reducedMotion) {
    var hCurX = 0, hCurY = 0, hTgtX = 0, hTgtY = 0, hRaf = null, hLastY = -1;

    /* THE LAG MUST NEVER EXCEED THE ROOM UNDER THE HERO. The foreground
       scrolls slower than the page, so it drifts DOWN the document; if
       that drift is bigger than the hero's bottom padding plus the next
       section's top padding, the hero rides into the section below.
       Phones are where it bit (Amber, July 2026: proof chips sitting
       over "The hardest part is not always doing the marketing") because
       the phone hero is min-height:0 — its box is exactly as tall as its
       content, so there is no slack at all to absorb the drift. */
    var heroEl = heroContent.closest(".hero");
    var shiftCap = 0;
    var measureHero = function () {
      if (!heroEl) { shiftCap = 0; return; }
      var pad = parseFloat(getComputedStyle(heroEl).paddingBottom) || 0;
      var next = heroEl.nextElementSibling;
      var nextPad = next ? (parseFloat(getComputedStyle(next).paddingTop) || 0) : 0;
      shiftCap = Math.max(0, (pad + nextPad) * 0.55);
    };
    measureHero();

    var hFrame = function () {
      hCurX += (hTgtX - hCurX) * 0.06;
      hCurY += (hTgtY - hCurY) * 0.06;
      var sy = window.scrollY;
      var vh = window.innerHeight;
      var shift = Math.min(Math.min(sy, vh) * 0.2, shiftCap);
      var op = Math.max(0, Math.min(1, 1 - (sy - vh * 0.5) / (vh * 0.7)));
      heroContent.style.transform =
        "perspective(1000px) translate3d(" + (-hCurX * 12).toFixed(1) + "px," +
        (shift - hCurY * 9).toFixed(1) + "px,0) rotateX(" + (hCurY * 2).toFixed(2) +
        "deg) rotateY(" + (-hCurX * 2.5).toFixed(2) + "deg)";
      heroContent.style.opacity = op.toFixed(3);
      var settled = Math.abs(hTgtX - hCurX) < 0.002 &&
                    Math.abs(hTgtY - hCurY) < 0.002 && sy === hLastY;
      hLastY = sy;
      hRaf = settled ? null : requestAnimationFrame(hFrame);
    };
    var hWake = function () { if (hRaf === null) hRaf = requestAnimationFrame(hFrame); };

    if (finePointer) {
      window.addEventListener("mousemove", function (e) {
        hTgtX = e.clientX / window.innerWidth - 0.5;
        hTgtY = e.clientY / window.innerHeight - 0.5;
        hWake();
      }, { passive: true });
    }
    window.addEventListener("scroll", hWake, { passive: true });
    /* iOS collapses its toolbar mid-scroll, which re-lays the page out;
       re-measure so the ceiling tracks the paddings that are in force. */
    window.addEventListener("resize", function () { measureHero(); hWake(); }, { passive: true });
    hWake();
  }

  /* ---------- 3D tilt on cards ----------
     Cards pivot toward the cursor in perspective, easing with a
     small lag; on leave they ease flat and hand control back to
     the stylesheet. Desktop fine-pointer only, skipped under
     reduced motion. */
  if (!reducedMotion && finePointer) {
    var TILT_MAX = 7; /* degrees */
    document.querySelectorAll(".card, .case, .cap-card, .quote-card").forEach(function (card) {
      var tx = 0, ty = 0, cx = 0, cy = 0, hovering = false, tRaf = null;

      var tFrame = function () {
        cx += (tx - cx) * 0.18;
        cy += (ty - cy) * 0.18;
        card.style.transform =
          "perspective(900px) rotateX(" + cy.toFixed(2) + "deg) rotateY(" + cx.toFixed(2) + "deg) translateY(-5px)";
        if (hovering || Math.abs(tx - cx) > 0.05 || Math.abs(ty - cy) > 0.05) {
          tRaf = requestAnimationFrame(tFrame);
        } else {
          card.style.transform = ""; /* back to stylesheet control */
          tRaf = null;
        }
      };

      card.addEventListener("pointermove", function (e) {
        var r = card.getBoundingClientRect();
        tx = ((e.clientX - r.left) / r.width - 0.5) * TILT_MAX * 2;
        ty = -((e.clientY - r.top) / r.height - 0.5) * TILT_MAX * 2;
        hovering = true;
        if (tRaf === null) tRaf = requestAnimationFrame(tFrame);
      });
      card.addEventListener("pointerleave", function () {
        hovering = false;
        tx = 0; ty = 0;
        if (tRaf === null) tRaf = requestAnimationFrame(tFrame);
      });
    });
  }

  /* ---------- Case disclosures (projects) ----------
     EVERY case starts closed, on every width (Amber, Nov 2026: "do not
     auto open case studies on the work page").
     Desktop used to open the first case in each chapter so the page
     never read as a bare list. That reason has gone: the chapters now
     carry three brief client entries that are not disclosures at all,
     and the deep cases show tag, title, scope and an impact line while
     closed, so nothing reads as bare. Opening one by default also
     decided for the reader which case mattered, and did it differently
     depending on their window width.
     A case linked to directly (/projects.html#perq, or a click on an
     in-page anchor) still opens, which is a different thing: that is
     the reader asking for it. */
  var caseRows = document.querySelectorAll(".case-d, .bld-d");
  if (caseRows.length) {
    /* A link can land on a case article (#perq) or on a build row
       (#intelligence-platform), which carries the id on the <li> that
       wraps the disclosure. Either way the target opens, or the link
       drops someone onto a closed row. */
    var openTarget = function () {
      var id = location.hash.slice(1);
      if (!id) return;
      var art = document.getElementById(id);
      if (!art) return;
      /* SELF OR DIRECT CHILD ONLY. This used to be a bare
         querySelector, which searches the whole subtree — so
         /projects#independent, a link the nav's Work menu actually
         serves, reached into the section, found the first disclosure
         anywhere inside it and opened The Log's teaser video on
         arrival. A hash that names a row opens that row; a hash that
         names a section is not a request to open anything in it.
         (2026-12-11, found rendering the rebuilt Work hub.) */
      var d = art.matches && art.matches(".case-d, .bld-d")
        ? art
        : art.querySelector(":scope > .case-d, :scope > .bld-d");
      if (!d) return;
      d.setAttribute("open", "");
      /* Opening it changes the page height above and below the anchor,
         so the browser's own jump has already landed in the wrong
         place. Re-scroll on the next frame, once the opened content has
         been laid out; scroll-margin-top keeps it clear of the two
         sticky bars. Always, not only when this call did the opening:
         the target may already be open because the reader opened it. */
      requestAnimationFrame(function () { art.scrollIntoView(); });
    };
    openTarget();
    window.addEventListener("hashchange", openTarget);
  }

  /* ---------- Work hub: category filter ----------
     The tabs are real anchor links to real sections, so with JavaScript
     off this page is four labelled sections and the bar jumps between
     them. With JavaScript they filter in place instead, which is the
     point of a hub: you should not have to scroll past leadership work
     to reach the client work.
     ONE CAVEAT worth keeping: a deep link to a ROW (#perq) must not
     filter. Only a hash that names a category section selects a tab. */
  var pfTabs = document.querySelector(".pf-tabs");
  if (pfTabs) {
    var tabs = [].slice.call(pfTabs.querySelectorAll("a[data-cat]"));
    var cats = [].slice.call(document.querySelectorAll("main section[data-cat]"));
    /* The situation router in the page head sets the same filter. It is
       matched by data-cat rather than by identity so the two controls
       cannot disagree about which tab is current. */
    var routers = [].slice.call(document.querySelectorAll(".pf-router a[data-cat]"));
    /* "Browse the full archive", under the featured heading. */
    var archive = [].slice.call(document.querySelectorAll(".pf-featured-all a[data-cat]"));
    /* Six states, not five. "featured" is the curated view and the one
       the page lands on; "all" opens every category and closes featured;
       a category tab shows that section alone. Featured is filtered as a
       block — it is a section with data-cat like the others, so the one
       rule below covers all six (Amber, 2026-12-11: "i also dont want to
       show all work, i want it listed as featured", and earlier, "all
       case studies shouldn't show if their tab isn't clicked"). */
    var apply = function (cat) {
      tabs.forEach(function (a) {
        if (a.getAttribute("data-cat") === cat) a.setAttribute("aria-current", "true");
        else a.removeAttribute("aria-current");
      });
      cats.forEach(function (s) {
        var own = s.getAttribute("data-cat");
        s.hidden = cat === "all" ? own === "featured" : own !== cat;
      });
    };
    tabs.concat(routers, archive).forEach(function (a) {
      a.addEventListener("click", function (e) {
        e.preventDefault();
        apply(a.getAttribute("data-cat"));
        /* The bar is sticky under the site nav. After a filter from the
           tabs the top of the remaining section can sit above the fold,
           so scroll back to the bar; after a filter from the router the
           reader is still at the top of the page, so leave them there. */
        if (routers.indexOf(a) === -1 && pfTabs.getBoundingClientRect().top < 0) {
          pfTabs.scrollIntoView();
        }
      });
    });
    /* A hash that names a CATEGORY selects that tab. A hash that names a
       ROW (#perq) selects the category that row lives in — it used to be
       ignored, which was safe while every section was on screen anyway,
       but now that the page lands on Featured an ignored hash would
       scroll to something the filter had just closed.
       On hashchange as well as on load: the nav's Work menu points at
       /projects#in-house and friends, so clicking one while already on
       this page changes the hash without a navigation. Without the
       listener the page would jump to a section that the filter had
       left hidden. */
    var fromHash = function () {
      var hash = location.hash.slice(1);
      var target = hash ? document.getElementById(hash) : null;
      var match = hash
        ? tabs.filter(function (a) { return a.getAttribute("href") === "#" + hash; })[0]
        : null;
      if (match) {
        apply(match.getAttribute("data-cat"));
        return;
      }
      var within = target && target.closest ? target.closest("section[data-cat]") : null;
      /* No hash, or one that names nothing on this page: the curated view.
         It is the landing state, not a strip above the categories. */
      apply(within ? within.getAttribute("data-cat") : "featured");
      /* The browser scrolled to the row while every section was still open.
         Hiding the other categories moves it, so put it back. */
      if (target && within) target.scrollIntoView();
    };
    fromHash();
    window.addEventListener("hashchange", fromHash);
  }

  /* ---------- Case study: section navigation ----------
     A slim sticky bar under the site header on the long case studies.
     It marks the section you are in; it does not filter anything, and
     the links are plain anchors so the page works without it.
     The observer margins put the "current" band in the upper third of
     the viewport, which is where a reader's eye actually is. A section
     that is merely passing the bottom of the screen is not the one
     being read. */
  var csNav = document.querySelector(".cst-nav");
  if (csNav) {
    var csLinks = [].slice.call(csNav.querySelectorAll("a[href^='#']"));
    var mark = function (id) {
      csLinks.forEach(function (a) {
        if (a.getAttribute("href") === "#" + id) a.setAttribute("aria-current", "true");
        else a.removeAttribute("aria-current");
      });
    };
    var csSecs = csLinks.map(function (a) {
      return document.getElementById(a.getAttribute("href").slice(1));
    }).filter(Boolean);
    /* The current chapter is the last one whose top has passed under the two
       sticky bars, not the first one touching a band. Two chapters overlap a
       band whenever one ends near the other's start, and the bar then lags a
       whole screen behind what is being read. */
    var csPick = function () {
      if (!csSecs.length) return;
      /* The line is the middle of the screen, not under the bars: a chapter
         is the one being read once its heading has climbed past there. At
         0.42 the bar flipped after the heading had already passed the
         middle, which reads as lag on every short chapter. */
      var line = Math.max(62 + 58 + 8, window.innerHeight * 0.5);
      var cur = csSecs[0];
      csSecs.forEach(function (s) {
        if (s.getBoundingClientRect().top <= line) cur = s;
      });
      var atEnd = window.innerHeight + window.scrollY >=
        document.documentElement.scrollHeight - 4;
      mark(atEnd ? csSecs[csSecs.length - 1].id : cur.id);
    };
    if ("IntersectionObserver" in window) {
      /* The observer is the trigger, not the answer: it fires when a chapter
         edge crosses the line, which is exactly when the answer changes. */
      var csObs = new IntersectionObserver(csPick, {
        rootMargin: "-" + (62 + 58) + "px 0px -62% 0px"
      });
      csSecs.forEach(function (s) { csObs.observe(s); });
      window.addEventListener("scroll", function () {
        if (csNav.dataset.q) return;
        csNav.dataset.q = "1";
        requestAnimationFrame(function () { csNav.removeAttribute("data-q"); csPick(); });
      }, { passive: true });
      csPick();
    } else {
      mark(csLinks[0].getAttribute("href").slice(1));
    }
    /* Clicking marks immediately rather than waiting for the scroll to
       settle, so the bar never looks unresponsive on a slow scroll. */
    csLinks.forEach(function (a) {
      a.addEventListener("click", function () { mark(a.getAttribute("href").slice(1)); });
    });
  }

  /* ---------- Asset lightbox ----------
     Client work opens in its own window rather than sitting on the
     page (Amber, July 2026). That is what solved it: the credit
     union's blue and the restoration site's photography never have to
     share a surface with the cream editorial layout, and each piece
     gets shown at a size where it can actually be read.
     Built on native <dialog>, which gives focus trapping, Escape and
     focus restore for free. Every trigger is a real <a href> to the
     full image, so with JS off a click still opens the asset. */
  var triggers = document.querySelectorAll(".art-open");
  if (triggers.length && typeof HTMLDialogElement === "function") {
    var lb = document.createElement("dialog");
    lb.className = "lightbox";
    /* The dialog is the full-viewport scrim; .lb-frame holds the
       fit-content grid so the arrows stay beside the asset instead of
       stretching to the screen edges. */
    lb.innerHTML =
      '<button class="lb-close" type="button" aria-label="Close">&#10005;</button>' +
      '<div class="lb-frame">' +
      '<button class="lb-nav lb-prev" type="button" aria-label="Previous">&#8592;</button>' +
      '<figure class="lb-stage"><figcaption></figcaption></figure>' +
      '<button class="lb-nav lb-next" type="button" aria-label="Next">&#8594;</button>' +
      '<span class="lb-count" aria-live="polite"></span>' +
      '</div>';
    var stage = lb.querySelector(".lb-stage");
    var cap = lb.querySelector("figcaption");
    /* built rather than templated: an image element with no src in
       markup is a broken image until the first open */
    var img = document.createElement("img");
    /* empty alt from the start: an image element with no alt is
       announced by its filename until one is set (2026-07 audit) */
    img.alt = "";
    stage.insertBefore(img, cap);
    /* A case study can offer a recording rather than a still. One stage,
       two elements, and only the one in use is in the accessibility tree:
       swapping src on a single element cannot do both. */
    var vid = document.createElement("video");
    vid.setAttribute("controls", "");
    vid.setAttribute("playsinline", "");
    vid.setAttribute("preload", "none");
    vid.hidden = true;
    stage.insertBefore(vid, cap);
    document.body.appendChild(lb);
    var count = lb.querySelector(".lb-count");
    var prev = lb.querySelector(".lb-prev");
    var next = lb.querySelector(".lb-next");
    var group = [];
    var at = 0;

    var show = function (i) {
      at = (i + group.length) % group.length;
      var href = group[at].href;
      var isVid = /\.(mp4|webm|mov)(\?|$)/i.test(href);
      vid.pause();
      if (isVid) {
        img.hidden = true;
        img.removeAttribute("src");
        vid.hidden = false;
        vid.poster = group[at].poster || "";
        vid.src = href;
      } else {
        vid.hidden = true;
        vid.removeAttribute("src");
        img.hidden = false;
        img.src = href;
        img.alt = group[at].cap;
      }
      cap.textContent = group[at].cap;
      count.textContent = group.length > 1 ? at + 1 + " / " + group.length : "";
      var many = group.length > 1;
      prev.hidden = next.hidden = !many;
    };

    /* A trigger carries its gallery one of two ways: it sits inside a
       [data-gallery] container alongside its siblings, or it is a lone
       text link that lists the rest in data-more. The second is what
       the Projects cases use, so a case can offer its work without
       previewing it on the page. */
    var collect = function (a) {
      var fig = a.closest("[data-gallery]");
      var sibs = fig ? fig.querySelectorAll(".art-open") : [];
      if (sibs.length > 1) {
        return [].map.call(sibs, function (l) {
          return { href: l.getAttribute("href"), cap: l.getAttribute("data-caption") || "", el: l };
        });
      }
      var list = [{ href: a.getAttribute("href"), cap: a.getAttribute("data-caption") || "",
                   poster: a.getAttribute("data-poster") || "", el: a }];
      var more = a.getAttribute("data-more");
      if (more) {
        try {
          JSON.parse(more).forEach(function (m) { list.push({ href: m[0], cap: m[1] || "" }); });
        } catch (err) { /* a malformed list just means a single asset */ }
      }
      return list;
    };

    triggers.forEach(function (a) {
      a.addEventListener("click", function (e) {
        /* modified clicks keep their normal meaning: open in a new tab */
        if (e.metaKey || e.ctrlKey || e.shiftKey || e.button !== 0) return;
        e.preventDefault();
        group = collect(a);
        var i = 0;
        group.forEach(function (g, n) { if (g.el === a) i = n; });
        show(i);
        document.documentElement.style.overflow = "hidden";
        lb.showModal();
      });
    });

    prev.addEventListener("click", function () { show(at - 1); });
    next.addEventListener("click", function () { show(at + 1); });
    lb.querySelector(".lb-close").addEventListener("click", function () { lb.close(); });
    /* clicking the backdrop closes; clicking the image does not */
    lb.addEventListener("click", function (e) {
      if (e.target === lb || e.target.classList.contains("lb-frame")) lb.close();
    });
    lb.addEventListener("keydown", function (e) {
      if (group.length < 2) return;
      if (e.key === "ArrowRight") { e.preventDefault(); show(at + 1); }
      if (e.key === "ArrowLeft") { e.preventDefault(); show(at - 1); }
    });
    /* the page must not scroll behind the dialog */
    lb.addEventListener("close", function () { document.documentElement.style.overflow = ""; });
  }

  /* ---------- Course page: mobile purchase bar ----------
     Revealed once the hero's own buy block has scrolled out of view,
     so the page never shows two identical CTAs at the same time. */
  var stickyBar = document.getElementById("crs-sticky");
  var heroBuy = document.querySelector(".page-course .head-copy .buy");
  if (stickyBar && heroBuy && "IntersectionObserver" in window) {
    new IntersectionObserver(function (entries) {
      stickyBar.classList.toggle("show", !entries[0].isIntersecting);
    }, { rootMargin: "0px 0px -40px 0px" }).observe(heroBuy);
  }

  /* ---------- Nav: scrolled state + mobile toggle ---------- */
  var nav = document.querySelector(".site-nav");
  var onScroll = function () {
    nav.classList.toggle("scrolled", window.scrollY > 8);
  };
  window.addEventListener("scroll", onScroll, { passive: true });
  onScroll();

  var toggle = document.querySelector(".nav-toggle");
  var links = document.getElementById("nav-links");
  if (toggle && links) {
    /* The panel is full height now, so the page behind it must not
       scroll under the menu (2026-07). */
    var lockScroll = function (on) {
      document.body.style.overflow = on ? "hidden" : "";
    };
    toggle.addEventListener("click", function () {
      var open = toggle.getAttribute("aria-expanded") === "true";
      toggle.setAttribute("aria-expanded", String(!open));
      links.classList.toggle("open", !open);
      lockScroll(!open);
    });
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && toggle.getAttribute("aria-expanded") === "true") {
        toggle.setAttribute("aria-expanded", "false");
        links.classList.remove("open");
        lockScroll(false);
        toggle.focus();
      }
    });
    links.addEventListener("click", function (e) {
      if (e.target.tagName === "A") {
        toggle.setAttribute("aria-expanded", "false");
        links.classList.remove("open");
        lockScroll(false);
      }
    });
  }

  /* ---------- Nav dropdowns ----------
     Two groups, and they are not the same shape. Shop is a disclosure
     BUTTON: there is no /shop page, so the trigger has nowhere to go.
     Services is a LINK to /services with a SEPARATE caret button beside
     it (Amber: click the word to go to Services, click the arrow to see
     the pages). Two targets, two jobs — the link never toggles and the
     caret never navigates, which is the only arrangement where both are
     unambiguous on a touchscreen. The menu therefore lists only real
     service pages, with no "All services" row restating the link.
     querySelectorAll, NOT querySelector. This block ran on the first
     .nav-drop only for as long as there was one, so adding Services in
     Sept 2026 would otherwise have shipped a caret with no click, no
     hover, no Escape and no arrow key — styled correctly and completely
     inert. Nothing in the CSS would have hinted at it.
     Pointer and keyboard both drive them. Hover only opens on a fine
     pointer, because on touch a hover-open menu swallows the first tap. */
  var drops = Array.prototype.slice.call(document.querySelectorAll(".nav-drop"));

  drops.forEach(function (drop) {
    /* The disclosure is the caret where there is one, and the trigger
       itself where the group has no separate caret (Shop). */
    var dropBtn = drop.querySelector(".nav-drop-toggle") || drop.querySelector(".nav-drop-btn");
    var dropLink = drop.querySelector(".nav-drop-link");
    var dropMenu = drop.querySelector(".nav-drop-menu");
    if (!dropBtn || !dropMenu) return;

    var setDrop = function (open) {
      dropBtn.setAttribute("aria-expanded", String(open));
      /* one at a time: two panels open at once overlap on desktop and
         make the mobile menu twice as long as the screen */
      if (open) {
        drops.forEach(function (other) {
          if (other !== drop) {
            other.querySelector(".nav-drop-btn").setAttribute("aria-expanded", "false");
          }
        });
      }
    };
    var isOpen = function () {
      return dropBtn.getAttribute("aria-expanded") === "true";
    };

    dropBtn.addEventListener("click", function () { setDrop(!isOpen()); });

    /* If the page you are on lives inside the group, MARK the group
       rather than opening it. Opening it rendered a permanently expanded
       panel over the Courses hero, with aria-expanded="true" before
       anyone had touched it (found in review, Aug 2026).
       .nav-drop-btn.is-current already carries the active-section
       treatment at both sizes — a coral underline on desktop, ink and
       weight in the mobile menu. */
    if (dropMenu.querySelector("[aria-current='page']")) {
      (dropLink || dropBtn).classList.add("is-current");
    }

    if (finePointer) {
      drop.addEventListener("mouseenter", function () { setDrop(true); });
      drop.addEventListener("mouseleave", function () { setDrop(false); });
    }

    /* focus leaving the whole group closes it, so tabbing past the last
       item does not leave a menu hanging open behind you */
    drop.addEventListener("focusout", function (e) {
      if (!drop.contains(e.relatedTarget)) setDrop(false);
    });

    drop.addEventListener("keydown", function (e) {
      if (e.key === "Escape" && isOpen()) {
        setDrop(false);
        dropBtn.focus();
      }
      /* down arrow from the button lands on the first item, the usual
         menu-button behaviour */
      if (e.key === "ArrowDown" && e.target === dropBtn) {
        e.preventDefault();
        setDrop(true);
        var first = dropMenu.querySelector("a");
        if (first) first.focus();
      }
    });
  });

  /* ONE outside-click listener for all of them, not one per group. */
  if (drops.length) {
    document.addEventListener("click", function (e) {
      /* the hamburger is "outside" every group, so without this guard
         opening the mobile menu instantly closed them again */
      if (toggle && toggle.contains(e.target)) return;
      drops.forEach(function (drop) {
        var btn = drop.querySelector(".nav-drop-btn");
        if (btn.getAttribute("aria-expanded") === "true" && !drop.contains(e.target)) {
          btn.setAttribute("aria-expanded", "false");
        }
      });
    });
  }

  /* ---------- Scroll reveal (auto-staggered inside grids) ---------- */
  var revealEls = document.querySelectorAll(".reveal");
  document.querySelectorAll(".card-grid, .cap-grid").forEach(function (grid) {
    Array.prototype.forEach.call(grid.children, function (child, i) {
      if (child.classList.contains("reveal") && !child.hasAttribute("data-delay")) {
        child.style.transitionDelay = Math.min(i * 0.08, 0.4) + "s";
      }
    });
  });
  if ("IntersectionObserver" in window && !reducedMotion) {
    var revealObserver = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        if (entry.isIntersecting) {
          entry.target.classList.add("in-view");
          revealObserver.unobserve(entry.target);
          /* Clear stagger delay once revealed so hover transitions
             aren't delayed afterwards */
          setTimeout(function () {
            entry.target.classList.add("settled");
            entry.target.style.transitionDelay = "";
          }, 1200);
        }
      });
    }, { threshold: 0.15, rootMargin: "0px 0px -40px 0px" });
    revealEls.forEach(function (el) { revealObserver.observe(el); });

    /* SAFETY SWEEP. The observer's 0.15 threshold is what gives the
       reveal its staged feel, and it is also how things get stranded:
       an element can go from below the fold to above it inside one
       frame during a fast scroll or an anchor jump and never register
       15% on screen, and an element inside a closed <details> has no
       area to measure at all. Either way it sits at opacity 0 forever.
       So anything that has reached the viewport gets revealed
       regardless of ratio, checked once per frame on scroll and again
       whenever a disclosure opens. */
    var sweepQueued = false;
    var sweep = function () {
      sweepQueued = false;
      var h = window.innerHeight;
      revealEls.forEach(function (el) {
        if (el.classList.contains("in-view")) return;
        var r = el.getBoundingClientRect();
        if (r.width === 0 && r.height === 0) return;   /* still collapsed */
        /* top < viewport bottom, with NO lower bound: anything the
           page has already scrolled past must be revealed too, or a
           fast scroll to the footer leaves a trail of blank sections */
        if (r.top < h) {
          el.classList.add("in-view");
          revealObserver.unobserve(el);
        }
      });
    };
    var queueSweep = function () {
      if (sweepQueued) return;
      sweepQueued = true;
      requestAnimationFrame(sweep);
    };
    window.addEventListener("scroll", queueSweep, { passive: true });
    window.addEventListener("resize", queueSweep, { passive: true });
    document.addEventListener("toggle", queueSweep, true);
  } else {
    revealEls.forEach(function (el) { el.classList.add("in-view"); });
  }

  /* The anchor-nav scrollspy was removed 2026-11-20. It observed the
     section a reader had scrolled to and coloured its tab. The only
     page with an .anchor-nav is now the Work hub, whose bar is a
     category filter: the state it shows is what is displayed, not
     where you are. Nothing else on the site has one. */

  /* ---------- Forms (front-only — wire to a real backend) ----------
     Per ux-guidelines: validate on blur, show the error below its own
     field (aria-invalid + linked .field-error), and focus the first
     invalid field on a failed submit. */
  var EMAIL_RE = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;

  function fieldError(field) {
    var ids = (field.getAttribute("aria-describedby") || "").split(/\s+/);
    for (var i = 0; i < ids.length; i++) {
      var el = document.getElementById(ids[i]);
      if (el && el.classList.contains("field-error")) return el;
    }
    return null;
  }

  function validateField(field) {
    var msg = "";
    if (!field.value.trim()) {
      msg = "This field is required.";
    } else if (field.type === "email" && !EMAIL_RE.test(field.value)) {
      msg = "Enter a valid email address, like you@company.com.";
    }
    var err = fieldError(field);
    if (err) {
      err.textContent = msg;
      err.classList.toggle("show", !!msg);
    }
    if (msg) field.setAttribute("aria-invalid", "true");
    else field.removeAttribute("aria-invalid");
    return !msg;
  }

  function handleForm(formId, statusId, successMsg) {
    var form = document.getElementById(formId);
    var status = document.getElementById(statusId);
    if (!form) return;
    var fields = form.querySelectorAll("[required]");

    fields.forEach(function (field) {
      field.addEventListener("blur", function () {
        if (field.value.trim()) validateField(field);
      });
      field.addEventListener("input", function () {
        if (field.getAttribute("aria-invalid")) validateField(field);
      });
    });

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var firstInvalid = null;
      fields.forEach(function (field) {
        if (!validateField(field) && !firstInvalid) firstInvalid = field;
      });
      if (firstInvalid) {
        status.textContent = "";
        firstInvalid.focus();
        return;
      }
      /* Netlify Forms: URL-encoded POST to the page path. On hosts
         without Netlify, the catch shows an honest email fallback. */
      var submitBtn = form.querySelector("[type='submit']");
      if (submitBtn) submitBtn.disabled = true;
      var showStatus = function (msg) {
        status.textContent = msg;
        status.classList.remove("show");
        void status.offsetWidth; /* restart the entrance on re-submit */
        status.classList.add("show");
      };
      fetch("/", {
        method: "POST",
        headers: { "Content-Type": "application/x-www-form-urlencoded" },
        body: new URLSearchParams(new FormData(form)).toString()
      }).then(function (res) {
        if (!res.ok) throw new Error(res.status);
        showStatus(successMsg);
        form.reset();
      }).catch(function () {
        showStatus("That didn't go through. Email me instead: amberfugedi@gmail.com");
      }).finally(function () {
        if (submitBtn) submitBtn.disabled = false;
      });
    });
  }
  handleForm("contact-form", "contact-status", "Got it — I'll be in touch soon.");
  handleForm("capture-form", "capture-status", "You're on the list.");

  /* CTA intent carries into the form: ?topic=consulting preselects */
  var topicField = document.getElementById("cf-topic");
  if (topicField) {
    var topicParam = new URLSearchParams(window.location.search).get("topic");
    if (topicParam && topicField.querySelector("option[value='" + topicParam + "']")) {
      topicField.value = topicParam;
    }
  }

  /* ---------- My Approach: "what looks like the problem" sweep ----------
     A highlight travels across the six possible causes once, when the
     row scrolls in, then clears — leaving every cause at full contrast.
     The point is that attention passes over all six without settling on
     one, and the resting state says the same thing statically.

     ONCE, not a loop (2026-09). The looping version needed a visible
     pause button to satisfy WCAG 2.2.2, and that button ended up the
     loudest element in the block. Six steps at 600ms is 3.6s, under the
     5s threshold, so no mechanism is required — the same shape as the
     course-assembly strip on Services. Colour only; nothing moves.
     Reduced motion: .dx-sweeping is never added and no timer starts, so
     the row renders in its resting state from the first paint. */
  var dxList = document.querySelector(".dx-list");
  if (dxList && !reducedMotion && "IntersectionObserver" in window) {
    var dxItems = Array.prototype.slice.call(dxList.children);
    dxList.classList.add("dx-sweeping");

    var dxObserver = new IntersectionObserver(function (entries, obs) {
      entries.forEach(function (entry) {
        if (!entry.isIntersecting) return;
        obs.unobserve(entry.target);
        var i = 0;
        var step = function () {
          dxItems.forEach(function (li) { li.classList.remove("is-spot"); });
          if (i >= dxItems.length) {
            /* Drop the class rather than leaving one lit: the resting
               state is all six equal, which is the actual argument. */
            dxList.classList.remove("dx-sweeping");
            return;
          }
          dxItems[i].classList.add("is-spot");
          i++;
          setTimeout(step, 600);
        };
        step();
      });
    }, { threshold: 0.3 });
    dxObserver.observe(dxList);
  }

  /* ---------- Quote marquee: visible pause control ----------
     Hover-pause isn't a mechanism on touch; WCAG 2.2.2 wants a
     control. Hidden on phones, where the quotes render static. */
  document.querySelectorAll(".quote-marquee").forEach(function (marquee) {
    var btn = document.createElement("button");
    btn.className = "marquee-toggle";
    btn.type = "button";
    btn.textContent = "Pause";
    btn.setAttribute("aria-pressed", "false");
    btn.addEventListener("click", function () {
      var paused = marquee.classList.toggle("paused");
      btn.textContent = paused ? "Play" : "Pause";
      btn.setAttribute("aria-pressed", String(paused));
    });
    marquee.parentNode.insertBefore(btn, marquee);
  });

  /* ---------- Purchase preview ----------
     The sale switch itself is entirely CSS, driven by data-sale on <html>
     (set before paint by a small inline script on the course pages), so
     the page is correct in both states with scripting off.

     Two jobs here, both private to a flagged session:
       1. Point the buy buttons at the TEST-mode Stripe link when
          ?buy=test is on, so the whole chain can be rehearsed for free.
       2. Show a badge, so the state is never in doubt.

     If the test link has not been filled in yet the buttons are
     DISABLED rather than left on the live link. A rehearsal that
     silently takes $297 is worse than one that does not run. */
  var root = document.documentElement;
  if (root.getAttribute("data-sale") === "open" &&
      document.querySelector(".crs-status, .buy-box")) {
    var label = "Purchase preview \u00b7 not public";

    if (root.getAttribute("data-pay") === "test") {
      var testLink = root.getAttribute("data-pay-test") || "";
      var buys = document.querySelectorAll('a[href*="buy.stripe.com"]');
      if (/^https:\/\/buy\.stripe\.com\//.test(testLink)) {
        buys.forEach(function (a) { a.setAttribute("href", testLink); });
        label = "Test mode \u00b7 card 4242 4242 4242 4242";
      } else {
        buys.forEach(function (a) {
          a.removeAttribute("href");
          a.setAttribute("aria-disabled", "true");
          a.classList.add("is-disabled");
        });
        label = "Test link not set \u00b7 buying is disabled";
      }
    }

    var flag = document.createElement("p");
    flag.className = "sale-flag";
    flag.textContent = label;
    document.body.appendChild(flag);
  }

  /* ---------- Homepage work filter ----------
     Buttons, not links: there are no per-category sections on the home
     page to anchor to. Without JS the control never appears to do
     anything, but every card is visible, which is the right failure.
     Cards are hidden with the `hidden` attribute rather than a class so
     they leave the accessibility tree as well as the layout. */
  var hwFilter = document.querySelector(".hw-filter");
  var hwGrid = document.getElementById("hw-grid");
  if (hwFilter && hwGrid) {
    var hwBtns = [].slice.call(hwFilter.querySelectorAll("button[data-hcat]"));
    var hwCards = [].slice.call(hwGrid.querySelectorAll("[data-hcat]"));
    hwBtns.forEach(function (btn) {
      btn.addEventListener("click", function () {
        var cat = btn.getAttribute("data-hcat");
        hwBtns.forEach(function (b) {
          b.setAttribute("aria-pressed", String(b === btn));
        });
        hwCards.forEach(function (card) {
          card.hidden = cat !== "all" && card.getAttribute("data-hcat") !== cat;
        });
      });
    });
  }

  /* ---------- Footer year ---------- */
  var year = document.getElementById("year");
  if (year) year.textContent = new Date().getFullYear();

  /* ================= Moved out of the pages, 2026-12-23 =================
     These three ran as inline <script> on /services and /expertise. Inline
     is what stops a Content-Security-Policy using script-src 'self', and
     they are the only reason a real policy was not already on the site.

     Each was already an IIFE that returns early when its elements are not
     on the page, so running them everywhere costs one failed querySelector
     per page and changes nothing. Moved verbatim; the only edit is the
     indentation needed to sit inside this file's own IIFE. They now run
     deferred rather than at parse time, which is right for all three:
     every one of them binds listeners to elements that must already
     exist. (The course pages' pre-paint flag is the opposite case and
     went to its own synchronous boot.js instead.) */

  /* ---- /services — "What sounds like you?" card grid ---- */
  /* ---- What sounds like you? — card grid ---- */
    (function () {
      var cards = Array.prototype.slice.call(document.querySelectorAll('.sp-card'));
      if (!cards.length) return;

      function setOpen(card, on) {
        var btn = card.querySelector('.sp-open');
        card.classList.toggle('open', on);
        btn.setAttribute('aria-expanded', String(on));
      }

      cards.forEach(function (card) {
        var openBtn  = card.querySelector('.sp-open');
        var closeBtn = card.querySelector('.sp-close');

        openBtn.addEventListener('click', function () {
          /* the front button is a toggle; only one card open at a time */
          var willOpen = !card.classList.contains('open');
          cards.forEach(function (c) { setOpen(c, willOpen && c === card); });
        });

        closeBtn.addEventListener('click', function () {
          setOpen(card, false);
          openBtn.focus();
        });

        card.addEventListener('keydown', function (e) {
          if (e.key === 'Escape' && card.classList.contains('open')) {
            setOpen(card, false);
            openBtn.focus();
          }
        });
      });
    }());

  /* ---- /expertise — hero graphic hover focus ---- */
  /* ---- Expertise hero graphic: hover focus ----
       A data attribute rather than :has(), which lost its own specificity
       duel and dimmed every circle at once. Pointer only: no focus ring
       work here because the graphic is decorative and every label is
       repeated as a real heading in "Where I help" below. */
    (function () {
      var svg = document.querySelector('.xph');
      if (!svg || !window.matchMedia('(hover: hover)').matches) return;
      svg.querySelectorAll('[data-area]').forEach(function (g) {
        g.addEventListener('pointerenter', function () {
          svg.setAttribute('data-focus', g.getAttribute('data-area'));
        });
        g.addEventListener('pointerleave', function () {
          svg.removeAttribute('data-focus');
        });
      });
      svg.addEventListener('pointerleave', function () { svg.removeAttribute('data-focus'); });
    }());

  /* ---- /expertise — one capability list open at a time ---- */
  /* ---- Where I help: one capability list open at a time ---- */
    (function () {
      var rows = Array.prototype.slice.call(document.querySelectorAll('.ch'));
      if (!rows.length) return;
      function set(row, on) {
        var btn = row.querySelector('.ch-toggle');
        if (!btn) return;
        row.classList.toggle('open', on);
        btn.setAttribute('aria-expanded', String(on));
        btn.querySelector('.ch-sign').textContent = on ? '\u2212' : '+';
        btn.querySelector('.ch-toggle-t').textContent = on ? 'Hide details' : 'What this can include';
      }
      rows.forEach(function (row) {
        var btn = row.querySelector('.ch-toggle');
        if (!btn) return;
        btn.addEventListener('click', function () {
          var open = !row.classList.contains('open');
          rows.forEach(function (r) { set(r, open && r === row); });
        });
      });
    }());
})();
