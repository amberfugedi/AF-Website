/* Merch: /merch (grid), /merch/<slug> (one product), /merch/bag.
   <body data-shop="grid|product|bag"> says which page this is.

   The catalog comes live from /api/shop/catalog (Printify behind a
   Netlify Function), the bag lives in localStorage, and checkout hands
   the bag to /api/shop/checkout, which re-prices it and opens Stripe.
   No motion is added here: state changes are text, focus and src swaps. */
(function () {
  "use strict";

  var page = document.body.getAttribute("data-shop");
  if (!page) return;

  var BAG_KEY = "af-shop-bag";
  var catalog = { products: [], shipping: 0 };
  var byId = {}, bySlug = {};

  // Printify's default view is not always the best one for a card. For
  // these, open on the Nth view of the chosen color (0 = first).
  var VIEW = {
    "6b1ca24a7771576db5097e11": 1, // two-tone mug: handle right, whole wordmark
    "6b1ca2467ee43857f00101d0": 3, // almond mug: wordmark and af. both showing
    "6b1ca513f675756e7d07ac89": 1, // look back hoodie: the design is on the back
    "6b1ca1fde340341f4605eed7": 1  // back of your head tee: eyes under the back collar
  };

  // ---- helpers ------------------------------------------------------------
  function money(cents) {
    var d = cents / 100;
    return "$" + (d % 1 ? d.toFixed(2) : String(d));
  }
  function el(tag, attrs, text) {
    var n = document.createElement(tag);
    if (attrs) for (var k in attrs) {
      if (k === "class") n.className = attrs[k];
      else n.setAttribute(k, attrs[k]);
    }
    if (text != null) n.textContent = text;
    return n;
  }
  function $(sel) { return document.querySelector(sel); }

  function readBag() {
    try { return JSON.parse(localStorage.getItem(BAG_KEY)) || []; } catch (e) { return []; }
  }
  function saveBag(bag) {
    try { localStorage.setItem(BAG_KEY, JSON.stringify(bag)); } catch (e) {}
  }
  function writeBag(bag) { saveBag(bag); refreshCount(); if (page === "bag") renderBag(); }

  function refreshCount() {
    var n = readBag().reduce(function (s, l) { return s + l.qty; }, 0);
    document.querySelectorAll("[data-bag-count]").forEach(function (c) { c.textContent = n ? " (" + n + ")" : ""; });
  }

  // The Printify descriptions run design, then garment spec, then "From
  // the made you look. collection by af." The design part leads; the spec
  // goes under Details; the collection line repeats the page heading.
  // "made you look." and "af." end in a full stop, so they are protected
  // before splitting, and only a stop followed by a space splits ("6.1 oz").
  function splitCopy(text) {
    var t = (text || "").replace(/\s*From the made you look\. collection by af\.?\s*$/i, "").trim();
    var safe = t.replace(/made you look\./g, "MYL\u0001").replace(/\baf\./g, "AF\u0001");
    var parts = safe.split(/(?<=[.!?])\s+/);
    var lead = "";
    while (parts.length && lead.length < 50) lead += (lead ? " " : "") + parts.shift();
    function back(s) { return s.replace(/MYL\u0001/g, "made you look.").replace(/AF\u0001/g, "af.").trim(); }
    return { lead: back(lead), rest: back(parts.join(" ")) };
  }

  function viewsFor(p, variantId) {
    return p.images.filter(function (im) { return im.variants.indexOf(variantId) !== -1; });
  }
  function startIndex(p, views) {
    if (VIEW[p.id] != null && views[VIEW[p.id]]) return VIEW[p.id];
    for (var i = 0; i < views.length; i++) if (views[i].isDefault) return i;
    return 0;
  }
  function cardImage(p, variantId) {
    var v = viewsFor(p, variantId);
    return v.length ? v[startIndex(p, v)] : p.images[0] || null;
  }
  function defaultVariant(p) {
    return p.variants.find(function (v) { return v.isDefault; }) || p.variants[0];
  }
  function priceLabel(p) {
    var prices = p.variants.map(function (v) { return v.price; });
    var lo = Math.min.apply(null, prices), hi = Math.max.apply(null, prices);
    return lo === hi ? money(lo) : "From " + money(lo);
  }
  function colorOption(p) { return p.options.find(function (o) { return o.type === "color"; }); }

  // ---- grid: /merch ---------------------------------------------------------
  function gridCard(p, idx) {
    var v = defaultVariant(p);
    var img = cardImage(p, v.id);
    var a = el("a", { class: "shop-card", href: "/merch/" + p.slug });
    var fig = el("div", { class: "shop-img" });
    if (img) fig.appendChild(el("img", { src: img.src, alt: "", loading: idx < 3 ? "eager" : "lazy", decoding: "async", width: "800", height: "800" }));
    a.appendChild(fig);
    var body = el("div", { class: "shop-card-body" });
    var head = el("div", { class: "shop-card-head" });
    head.appendChild(el("h3", null, p.name));
    head.appendChild(el("p", { class: "shop-price" }, priceLabel(p)));
    body.appendChild(head);
    body.appendChild(el("p", { class: "shop-desc" }, splitCopy(p.description).lead));
    var c = colorOption(p);
    if (c && c.values.length > 1) {
      var dots = el("p", { class: "shop-card-colors" });
      var row = el("span", { class: "shop-mini-dots", "aria-hidden": "true" });
      c.values.slice(0, 8).forEach(function (val) {
        var d = el("span", { class: "shop-mini-dot" });
        if (val.hex) d.style.background = val.hex;
        row.appendChild(d);
      });
      dots.appendChild(row);
      dots.appendChild(el("span", null, c.values.length + " colors"));
      body.appendChild(dots);
    }
    a.appendChild(body);
    return a;
  }

  function renderGrid() {
    var grid = $("[data-shop-grid]");
    grid.textContent = "";
    catalog.products.forEach(function (p, i) { grid.appendChild(gridCard(p, i)); });
  }

  // ---- product: /merch/<slug> ----------------------------------------------
  function findVariant(p, chosen) {
    return p.variants.find(function (v) {
      return chosen.every(function (id) { return v.options.indexOf(id) !== -1; });
    });
  }

  function renderProduct() {
    var slug = window.location.pathname.replace(/\/+$/, "").split("/").pop();
    var p = bySlug[slug];
    var root = $("[data-product]");
    if (!p) {
      $("[data-product-name]").textContent = "Not found";
      $("[data-crumb-name]").textContent = "Not found";
      var miss = el("p", { class: "shop-status" });
      miss.appendChild(document.createTextNode("That item is not in the shop any more. "));
      miss.appendChild(el("a", { href: "/merch" }, "See everything in the shop"));
      root.parentNode.insertBefore(miss, root);
      $("[data-shop-status]").hidden = true;
      $("[data-gallery]").hidden = true;
      return;
    }

    document.title = p.name + " · made you look. by af.";
    var nameEl = $("[data-product-name]");
    nameEl.textContent = "";
    // The page-top emphasis: the last word of the name sits on a tab.
    var words = p.name.split(" ");
    var last = words.pop();
    if (words.length) nameEl.appendChild(document.createTextNode(words.join(" ") + " "));
    nameEl.appendChild(el("span", { class: "tab-em tab-butter" }, last));
    $("[data-crumb-name]").textContent = p.name;

    var start = defaultVariant(p);
    var chosen = {};
    p.options.forEach(function (o, i) {
      var match = o.values.find(function (val) { return start.options.indexOf(val.id) !== -1; });
      chosen[i] = (match || o.values[0]).id;
    });

    // Gallery
    var main = $("[data-main-img]");
    var thumbs = $("[data-thumbs]");
    var views = [];
    function colorLabel() {
      var ci = p.options.findIndex(function (o) { return o.type === "color"; });
      if (ci < 0) return "";
      var val = p.options[ci].values.find(function (x) { return x.id === chosen[ci]; });
      return val ? val.title : "";
    }
    function showView(i) {
      var im = views[i];
      if (!im) return;
      main.src = im.src;
      var colorName = colorLabel();
      main.alt = p.name + (colorName ? ", " + colorName : "") + ", view " + (i + 1) + " of " + views.length;
      thumbs.querySelectorAll("button").forEach(function (b, k) { b.setAttribute("aria-pressed", k === i ? "true" : "false"); });
    }
    function buildGallery(v) {
      views = viewsFor(p, v.id);
      if (!views.length) views = p.images.slice(0, 1);
      thumbs.textContent = "";
      views.forEach(function (im, i) {
        var li = el("li");
        var b = el("button", { type: "button", class: "shop-thumb", "aria-label": "View " + (i + 1) + " of " + views.length, "aria-pressed": "false" });
        b.appendChild(el("img", { src: im.src, alt: "", loading: "lazy", width: "120", height: "120" }));
        b.addEventListener("click", function () { showView(i); });
        li.appendChild(b);
        thumbs.appendChild(li);
      });
      thumbs.hidden = views.length < 2;
      showView(startIndex(p, views));
    }

    // Copy
    var copy = splitCopy(p.description);
    $("[data-product-lead]").textContent = copy.lead;
    $("[data-product-spec]").textContent = copy.rest;
    $("[data-product-details]").hidden = !copy.rest;

    // Options
    var form = $("[data-product-form]");
    var fields = $("[data-product-fields]");
    var price = $("[data-product-price]");
    var add = $("[data-add]");
    var msg = $("[data-added]");
    fields.textContent = "";
    function ids() { return p.options.map(function (o, i) { return chosen[i]; }); }

    var fixed = p.options.filter(function (o) { return o.values.length === 1; }).map(function (o) { return o.values[0].title; });
    if (fixed.length) fields.appendChild(el("p", { class: "shop-fixed" }, fixed.join(" · ")));

    p.options.forEach(function (o, i) {
      if (o.values.length === 1) return;
      if (o.type === "color") {
        var fs = el("fieldset", { class: "shop-swatches" });
        var lg = el("legend");
        lg.appendChild(document.createTextNode(o.name + ": "));
        lg.appendChild(el("span", { class: "shop-swatch-name", "data-color-name": "" }));
        fs.appendChild(lg);
        var row = el("div", { class: "shop-swatch-row" });
        o.values.forEach(function (val) {
          var lab = el("label", { class: "shop-swatch", title: val.title });
          var input = el("input", { type: "radio", name: "o" + i, value: String(val.id) });
          if (val.id === chosen[i]) input.checked = true;
          input.addEventListener("change", function () { chosen[i] = val.id; sync(); });
          var dot = el("span", { class: "shop-dot", "aria-hidden": "true" });
          if (val.hex) dot.style.background = val.hex;
          lab.appendChild(input);
          lab.appendChild(dot);
          lab.appendChild(el("span", { class: "visually-hidden" }, val.title));
          row.appendChild(lab);
        });
        fs.appendChild(row);
        fields.appendChild(fs);
      } else {
        var wrap = el("label", { class: "shop-select" });
        wrap.appendChild(el("span", null, o.name));
        var sel = el("select", { name: "o" + i });
        o.values.forEach(function (val) {
          var opt = el("option", { value: String(val.id) }, val.title);
          if (val.id === chosen[i]) opt.selected = true;
          sel.appendChild(opt);
        });
        sel.addEventListener("change", function () { chosen[i] = Number(sel.value); sync(); });
        wrap.appendChild(sel);
        fields.appendChild(wrap);
      }
    });

    var shownColor = null;
    function sync() {
      // Disable a value that has no enabled variant with the other choices.
      p.options.forEach(function (o, i) {
        o.values.forEach(function (val) {
          var trial = ids(); trial[i] = val.id;
          var input = form.querySelector('[name="o' + i + '"][value="' + val.id + '"]');
          if (input) input.disabled = !findVariant(p, trial);
        });
      });
      // If the combination does not exist, move a later option to one that does.
      var v = findVariant(p, ids());
      for (var i = p.options.length - 1; i >= 0 && !v; i--) {
        p.options[i].values.some(function (val) {
          var trial = ids(); trial[i] = val.id;
          if (findVariant(p, trial)) { chosen[i] = val.id; return true; }
        });
        v = findVariant(p, ids());
      }
      form.querySelectorAll("select").forEach(function (s) { s.value = String(chosen[Number(s.name.slice(1))]); });
      form.querySelectorAll('input[type="radio"]').forEach(function (r) { r.checked = Number(r.value) === chosen[Number(r.name.slice(1))]; });
      var cn = form.querySelector("[data-color-name]");
      if (cn) cn.textContent = colorLabel();
      add.disabled = !v;
      price.textContent = v ? money(v.price) : priceLabel(p);
      msg.textContent = "";
      // Same color, same pictures: rebuild the gallery only when it changes,
      // so picking a size does not throw away the view someone is on.
      if (v && colorLabel() !== shownColor) {
        shownColor = colorLabel();
        buildGallery(v);
      }
      return v;
    }

    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var v = sync();
      if (!v) return;
      var bag = readBag();
      var line = bag.find(function (l) { return l.variant === v.id; });
      if (line) line.qty = Math.min(10, line.qty + 1);
      else bag.push({ product: p.id, variant: v.id, qty: 1 });
      writeBag(bag);
      msg.textContent = "";
      msg.appendChild(document.createTextNode("Added to your bag. "));
      msg.appendChild(el("a", { href: "/merch/bag" }, "View bag"));
    });

    $("[data-shop-status]").hidden = true;
    root.hidden = false;
    sync();

    // Three more pieces, starting after this one, so every page shows a
    // different set.
    var others = catalog.products.filter(function (x) { return x.id !== p.id; });
    var at = catalog.products.indexOf(p);
    var pick = others.slice(at).concat(others.slice(0, at)).slice(0, 3);
    if (pick.length) {
      var more = $("[data-more-grid]");
      pick.forEach(function (x, i) { more.appendChild(gridCard(x, 3 + i)); });
      $("[data-more]").hidden = false;
    }
  }

  // ---- bag: /merch/bag -------------------------------------------------------
  function lineInfo(l) {
    var p = byId[l.product];
    if (!p) return null;
    var v = p.variants.find(function (x) { return x.id === l.variant; });
    if (!v) return null;
    return { p: p, v: v, img: cardImage(p, v.id) };
  }

  function renderBag() {
    var bag = readBag();
    var loaded = catalog.products.length > 0;
    if (loaded) {
      var kept = bag.filter(lineInfo); // drop anything no longer sold in that option
      if (kept.length !== bag.length) { bag = kept; saveBag(bag); refreshCount(); }
    }
    var list = $("[data-bag-lines]");
    list.textContent = "";
    var subtotal = 0;
    bag.forEach(function (l, i) {
      var info = loaded ? lineInfo(l) : null;
      var li = el("li", { class: "shop-line" });
      if (info && info.img) li.appendChild(el("img", { src: info.img.src, alt: "", width: "72", height: "72", loading: "lazy" }));
      var meta = el("div", { class: "shop-line-meta" });
      var t = el("p", { class: "shop-line-title" });
      if (info) t.appendChild(el("a", { href: "/merch/" + info.p.slug }, info.p.name));
      else t.textContent = "Loading…";
      meta.appendChild(t);
      if (info) meta.appendChild(el("p", { class: "shop-line-opt" }, info.v.title));
      li.appendChild(meta);

      var qty = el("label", { class: "shop-qty" });
      qty.appendChild(el("span", { class: "visually-hidden" }, "Quantity"));
      var sel = el("select");
      for (var q = 1; q <= 10; q++) {
        var o = el("option", { value: String(q) }, String(q));
        if (q === l.qty) o.selected = true;
        sel.appendChild(o);
      }
      sel.addEventListener("change", function () { var b = readBag(); b[i].qty = Number(sel.value); writeBag(b); });
      qty.appendChild(sel);
      li.appendChild(qty);

      var cost = info ? info.v.price * l.qty : 0;
      subtotal += cost;
      li.appendChild(el("p", { class: "shop-line-price" }, info ? money(cost) : ""));
      var rm = el("button", { class: "shop-remove", type: "button" }, "Remove");
      if (info) rm.setAttribute("aria-label", "Remove " + info.p.name + ", " + info.v.title);
      rm.addEventListener("click", function () {
        var b = readBag(); b.splice(i, 1); writeBag(b);
        $("[data-bag-panel]").focus({ preventScroll: true });
      });
      li.appendChild(rm);
      list.appendChild(li);
    });

    var has = bag.length > 0;
    $("[data-bag-empty]").hidden = has;
    $("[data-bag-totals]").hidden = !has || !loaded;
    $("[data-bag-actions]").hidden = !has || !loaded;
    $("[data-bag-note]").hidden = !has;
    if (loaded) {
      $("[data-bag-subtotal]").textContent = money(subtotal);
      $("[data-bag-shipping]").textContent = money(catalog.shipping);
      $("[data-bag-total]").textContent = money(subtotal + catalog.shipping);
      var taxNote = $("[data-tax-note]");
      if (taxNote) taxNote.hidden = !catalog.tax;
    }
  }

  function wireCheckout() {
    var btn = $("[data-checkout]");
    var errorEl = $("[data-bag-error]");
    btn.addEventListener("click", function () {
      var bag = readBag();
      if (!bag.length) return;
      errorEl.hidden = true;
      btn.disabled = true;
      btn.textContent = "Opening checkout…";
      fetch("/api/shop/checkout", {
        method: "POST",
        headers: { "content-type": "application/json" },
        body: JSON.stringify({ items: bag, page: "/merch/bag" }),
      })
        .then(function (r) { return r.json().then(function (d) { return { ok: r.ok, d: d }; }); })
        .then(function (res) {
          if (res.ok && res.d.url && /^https:\/\/checkout\.stripe\.com\//.test(res.d.url)) {
            window.location.href = res.d.url;
            return;
          }
          throw new Error(res.d.error || "");
        })
        .catch(function (err) {
          errorEl.textContent = err.message && err.message !== "Failed to fetch" ? err.message : "Checkout could not open right now. Nothing has been charged.";
          errorEl.hidden = false;
          btn.disabled = false;
          btn.textContent = "Check out";
        });
    });

    var params = new URLSearchParams(window.location.search);
    if (params.get("order") === "placed") {
      saveBag([]);
      refreshCount();
      var placed = $("[data-placed]");
      placed.hidden = false;
      placed.focus({ preventScroll: true });
      history.replaceState(null, "", window.location.pathname);
    }
  }

  // ---- load -------------------------------------------------------------------
  refreshCount();
  if (page === "bag") { wireCheckout(); renderBag(); }

  fetch("/api/shop/catalog")
    .then(function (r) { if (!r.ok) throw new Error(); return r.json(); })
    .then(function (data) {
      catalog = data;
      data.products.forEach(function (p) { byId[p.id] = p; bySlug[p.slug] = p; });
      var badge = $("[data-shop-badge]");
      if (badge) {
        badge.textContent = data.mode === "test"
          ? "Preview · not public · Stripe test mode, card 4242 4242 4242 4242"
          : "Preview · not public";
        badge.hidden = false;
      }
      if (page === "grid") renderGrid();
      if (page === "product") renderProduct();
      if (page === "bag") renderBag();
    })
    .catch(function () {
      var s = $("[data-shop-status]");
      if (s) s.textContent = "The shop could not load right now. Try again in a minute, or email amberfugedi@gmail.com to order.";
    });
})();
