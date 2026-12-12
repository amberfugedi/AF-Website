/* Merch, /merch. Every visible product in the Printify shop is listed.
   A page can narrow that to one Printify tag with <body data-collection>.
   The catalog comes live from /api/shop/catalog (Printify behind a
   Netlify Function), the bag lives in localStorage, and checkout hands
   the bag to /api/shop/checkout, which re-prices it and opens Stripe.
   No motion is added here: state changes are text and focus only. */
(function () {
  "use strict";

  var BAG_KEY = "af-shop-bag";
  var grid = document.querySelector("[data-shop-grid]");
  if (!grid) return;

  var catalog = { products: [], shipping: 0 };
  var byId = {};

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

  // The Printify descriptions run design, then garment spec, then "From
  // the made you look. collection by af." The card shows the design part;
  // the spec goes under Details; the collection line is the page heading
  // already. "made you look." and "af." end in a full stop, so they are
  // protected before splitting into sentences.
  function splitCopy(text) {
    var t = (text || "").replace(/\s*From the made you look\. collection by af\.?\s*$/i, "").trim();
    var safe = t.replace(/made you look\./g, "MYL\u0001").replace(/\baf\./g, "AF\u0001");
    // Split only where a full stop is followed by a space, so "6.1 oz" holds.
    var parts = safe.split(/(?<=[.!?])\s+/);
    var lead = "";
    while (parts.length && lead.length < 50) lead += (lead ? " " : "") + parts.shift();
    function back(s) { return s.replace(/MYL\u0001/g, "made you look.").replace(/AF\u0001/g, "af.").trim(); }
    return { lead: back(lead), rest: back(parts.join(" ")) };
  }

  // ---- bag --------------------------------------------------------------
  function readBag() {
    try { return JSON.parse(localStorage.getItem(BAG_KEY)) || []; } catch (e) { return []; }
  }
  function writeBag(bag) {
    try { localStorage.setItem(BAG_KEY, JSON.stringify(bag)); } catch (e) {}
    renderBag();
  }

  // ---- product cards ----------------------------------------------------
  // Printify's default view is not always the best one. For these, use
  // the Nth view of the chosen colour instead (0 = first). The mugs'
  // default angle cuts the wordmark off at the edge.
  var VIEW = {
    "6b1ca24a7771576db5097e11": 1, // mug — accent: handle right, full wordmark
    "6b1ca2467ee43857f00101d0": 3  // mug — almond: wordmark and af. both showing
  };

  function imageFor(p, variantId) {
    if (VIEW[p.id] != null) {
      var views = p.images.filter(function (im) { return im.variants.indexOf(variantId) !== -1; });
      if (views[VIEW[p.id]]) return views[VIEW[p.id]];
    }
    var hit = null;
    p.images.forEach(function (im) {
      if (im.variants.indexOf(variantId) === -1) return;
      if (!hit || (im.isDefault && !hit.isDefault) || (im.position === "front" && hit.position !== "front" && !hit.isDefault)) hit = im;
    });
    return hit || p.images[0] || null;
  }

  function findVariant(p, chosen) {
    return p.variants.find(function (v) {
      return chosen.every(function (id) { return v.options.indexOf(id) !== -1; });
    });
  }

  function priceLabel(p) {
    var prices = p.variants.map(function (v) { return v.price; });
    var lo = Math.min.apply(null, prices), hi = Math.max.apply(null, prices);
    return lo === hi ? money(lo) : "From " + money(lo);
  }

  function card(p, idx) {
    var start = p.variants.find(function (v) { return v.isDefault; }) || p.variants[0];
    var chosen = {}; // option index -> value id
    p.options.forEach(function (o, i) {
      var match = o.values.find(function (val) { return start.options.indexOf(val.id) !== -1; });
      chosen[i] = (match || o.values[0]).id;
    });

    var art = el("article", { class: "shop-card" });
    var fig = el("div", { class: "shop-img" });
    var img = el("img", { alt: "", loading: idx < 3 ? "eager" : "lazy", decoding: "async", width: "800", height: "800" });
    fig.appendChild(img);
    art.appendChild(fig);

    var body = el("div", { class: "shop-card-body" });
    var head = el("div", { class: "shop-card-head" });
    var titleId = "p-" + p.id;
    head.appendChild(el("h3", { id: titleId }, p.title));
    var price = el("p", { class: "shop-price" });
    head.appendChild(price);
    body.appendChild(head);
    var copy = splitCopy(p.description);
    body.appendChild(el("p", { class: "shop-desc" }, copy.lead));
    if (copy.rest) {
      var det = el("details", { class: "shop-details" });
      det.appendChild(el("summary", null, "Details"));
      det.appendChild(el("p", null, copy.rest));
      body.appendChild(det);
    }

    var form = el("form", { class: "shop-form", "aria-labelledby": titleId });
    p.options.forEach(function (o, i) {
      if (o.values.length === 1) return; // shown together below
      if (o.type === "color") {
        var fs = el("fieldset", { class: "shop-swatches" });
        var lg = el("legend");
        lg.appendChild(document.createTextNode(o.name + ": "));
        var current = el("span", { class: "shop-swatch-name" });
        lg.appendChild(current);
        fs.appendChild(lg);
        var row = el("div", { class: "shop-swatch-row" });
        o.values.forEach(function (val) {
          var lab = el("label", { class: "shop-swatch", title: val.title });
          var input = el("input", { type: "radio", name: p.id + "-o" + i, value: String(val.id) });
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
        fs._current = current;
        fs._index = i;
        form.appendChild(fs);
      } else {
        var wrap = el("label", { class: "shop-select" });
        wrap.appendChild(el("span", null, o.name));
        var sel = el("select", { name: p.id + "-o" + i });
        o.values.forEach(function (val) {
          var opt = el("option", { value: String(val.id) }, val.title);
          if (val.id === chosen[i]) opt.selected = true;
          sel.appendChild(opt);
        });
        sel.addEventListener("change", function () { chosen[i] = Number(sel.value); sync(); });
        sel._index = i;
        wrap.appendChild(sel);
        form.appendChild(wrap);
      }
    });

    // Options with one value are facts, not choices: one quiet line.
    var fixed = p.options.filter(function (o) { return o.values.length === 1; })
      .map(function (o) { return o.values[0].title; });
    if (fixed.length) form.insertBefore(el("p", { class: "shop-fixed" }, fixed.join(" · ")), form.firstChild);

    var add = el("button", { class: "btn btn-primary", type: "submit" }, "Add to bag");
    var msg = el("p", { class: "shop-added", "aria-live": "polite" });
    form.appendChild(add);
    form.appendChild(msg);
    body.appendChild(form);
    art.appendChild(body);

    function ids() { return p.options.map(function (o, i) { return chosen[i]; }); }

    function sync() {
      // Grey out a value that has no enabled variant with the other choices.
      p.options.forEach(function (o, i) {
        o.values.forEach(function (val) {
          var trial = ids(); trial[i] = val.id;
          var ok = !!findVariant(p, trial);
          var input = form.querySelector('[name="' + p.id + "-o" + i + '"][value="' + val.id + '"]');
          if (input) input.disabled = !ok;
        });
      });
      // If the current combination does not exist, move the later option
      // to its first value that does.
      var v = findVariant(p, ids());
      if (!v) {
        for (var i = p.options.length - 1; i >= 0 && !v; i--) {
          p.options[i].values.some(function (val) {
            var trial = ids(); trial[i] = val.id;
            if (findVariant(p, trial)) { chosen[i] = val.id; return true; }
          });
          v = findVariant(p, ids());
        }
        form.querySelectorAll("select").forEach(function (s) { s.value = String(chosen[s._index]); });
        form.querySelectorAll('input[type="radio"]').forEach(function (r) { r.checked = Number(r.value) === chosen[Number(r.name.split("-o")[1])]; });
      }
      form.querySelectorAll("fieldset").forEach(function (fs) {
        var val = p.options[fs._index].values.find(function (x) { return x.id === chosen[fs._index]; });
        fs._current.textContent = val ? val.title : "";
      });
      add.disabled = !v;
      price.textContent = v ? money(v.price) : priceLabel(p);
      var im = v ? imageFor(p, v.id) : p.images[0];
      if (im) {
        img.src = im.src;
        var colour = form.querySelector(".shop-swatch-name");
        img.alt = p.title + (colour && colour.textContent ? ", " + colour.textContent : "");
      }
      msg.textContent = "";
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
      msg.appendChild(document.createTextNode("Added. "));
      msg.appendChild(el("a", { href: "#bag" }, "View bag"));
    });

    sync();
    return art;
  }

  // ---- bag rendering ----------------------------------------------------
  function lineInfo(l) {
    var p = byId[l.product];
    if (!p) return null;
    var v = p.variants.find(function (x) { return x.id === l.variant; });
    if (!v) return null;
    return { p: p, v: v, img: imageFor(p, v.id) };
  }

  function renderBag() {
    var bag = readBag();
    var loaded = catalog.products.length > 0;
    if (loaded) {
      // Drop anything Printify no longer sells in that option.
      var kept = bag.filter(lineInfo);
      if (kept.length !== bag.length) { bag = kept; try { localStorage.setItem(BAG_KEY, JSON.stringify(bag)); } catch (e) {} }
    }
    var count = bag.reduce(function (n, l) { return n + l.qty; }, 0);
    document.querySelectorAll("[data-bag-count]").forEach(function (n) { n.textContent = count ? " (" + count + ")" : ""; });

    var list = document.querySelector("[data-bag-lines]");
    list.textContent = "";
    var subtotal = 0;
    bag.forEach(function (l, i) {
      var info = loaded ? lineInfo(l) : null;
      var li = el("li", { class: "shop-line" });
      if (info && info.img) li.appendChild(el("img", { src: info.img.src, alt: "", width: "72", height: "72", loading: "lazy" }));
      var meta = el("div", { class: "shop-line-meta" });
      meta.appendChild(el("p", { class: "shop-line-title" }, info ? info.p.title : "Loading…"));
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
      if (info) rm.setAttribute("aria-label", "Remove " + info.p.title + ", " + info.v.title);
      rm.addEventListener("click", function () {
        var b = readBag(); b.splice(i, 1); writeBag(b);
        document.getElementById("bag").focus({ preventScroll: true });
      });
      li.appendChild(rm);
      list.appendChild(li);
    });

    var has = bag.length > 0;
    document.querySelector("[data-bag-empty]").hidden = has;
    document.querySelector("[data-bag-totals]").hidden = !has || !loaded;
    document.querySelector("[data-bag-actions]").hidden = !has || !loaded;
    document.querySelector("[data-bag-note]").hidden = !has;
    if (loaded) {
      document.querySelector("[data-bag-subtotal]").textContent = money(subtotal);
      document.querySelector("[data-bag-shipping]").textContent = money(catalog.shipping);
    }
  }

  // ---- checkout ---------------------------------------------------------
  var checkoutBtn = document.querySelector("[data-checkout]");
  var errorEl = document.querySelector("[data-bag-error]");
  checkoutBtn.addEventListener("click", function () {
    var bag = readBag();
    if (!bag.length) return;
    errorEl.hidden = true;
    checkoutBtn.disabled = true;
    checkoutBtn.textContent = "Opening checkout…";
    fetch("/api/shop/checkout", {
      method: "POST",
      headers: { "content-type": "application/json" },
      body: JSON.stringify({ items: bag, page: window.location.pathname }),
    })
      .then(function (r) { return r.json().then(function (d) { return { ok: r.ok, d: d }; }); })
      .then(function (res) {
        if (res.ok && res.d.url && /^https:\/\/checkout\.stripe\.com\//.test(res.d.url)) {
          window.location.href = res.d.url;
          return;
        }
        throw new Error(res.d.error || "Checkout could not open right now. Nothing has been charged.");
      })
      .catch(function (err) {
        errorEl.textContent = err.message && err.message !== "Failed to fetch" ? err.message : "Checkout could not open right now. Nothing has been charged.";
        errorEl.hidden = false;
        checkoutBtn.disabled = false;
        checkoutBtn.textContent = "Check out";
      });
  });

  // ---- order placed -----------------------------------------------------
  var params = new URLSearchParams(window.location.search);
  if (params.get("order") === "placed") {
    try { localStorage.removeItem(BAG_KEY); } catch (e) {}
    var placed = document.querySelector("[data-placed]");
    placed.hidden = false;
    placed.focus({ preventScroll: true });
    history.replaceState(null, "", window.location.pathname);
  }

  // ---- load -------------------------------------------------------------
  renderBag();
  var tag = document.body.getAttribute("data-collection");
  fetch("/api/shop/catalog" + (tag ? "?tag=" + encodeURIComponent(tag) : ""))
    .then(function (r) { if (!r.ok) throw new Error(); return r.json(); })
    .then(function (data) {
      catalog = data;
      data.products.forEach(function (p) { byId[p.id] = p; });
      var taxNote = document.querySelector("[data-tax-note]");
      if (taxNote) taxNote.hidden = !data.tax;
      grid.textContent = "";
      data.products.forEach(function (p, i) { grid.appendChild(card(p, i)); });
      if (data.mode === "test") {
        var badge = document.querySelector("[data-shop-badge]");
        badge.textContent = "Preview · not public · Stripe test mode, card 4242 4242 4242 4242";
        badge.hidden = false;
      } else {
        document.querySelector("[data-shop-badge]").hidden = false;
      }
      renderBag();
    })
    .catch(function () {
      grid.querySelector("[data-shop-status]").textContent = "The collection could not load right now. Try again in a minute, or email amberfugedi@gmail.com to order.";
    });
})();
