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
  // these, open on the named camera of the chosen color. Keyed by product
  // id: if a product is re-created in Printify, its new id goes here.
  var VIEW = {
    "6b1cbfac32f8c4fad2021ece": "right", // two-tone mug: handle right, whole wordmark
    "6b1cbfa87771576db509a194": "right", // almond mug: wordmark and af. both showing
    "6b1cbe71fe65ec61e60faced": "back",  // look back hoodie: the design is on the back
    "6b1cbf5332f8c4fad2021e58": "back",  // back of your head tee: eyes under the back collar
    // made you look. graphic hoodies and crewnecks: the graphic is on the
    // back, the front carries only a small af., so every front looks alike
    "6b1efd1a6db1e425240ae252": "back", // lemonade stand hoodie
    "6b1efe3942f89e3e5601e9be": "back", // good day hoodie
    "6b1efe3e436ab505360a7b12": "back", // road trip hoodie
    "6b1efe41d72a6a00350788e4": "back", // the strut hoodie
    "6b1efe456db1e425240ae385": "back", // beach walk hoodie
    "6b1efe496db1e425240ae38a": "back", // sun's out hoodie
    "6b1efcde64142f35a7037f47": "back", // lemonade stand crewneck
    "6b1efdfa6db1e425240ae328": "back", // good day crewneck
    "6b1efdfea10903733e0d7daf": "back", // road trip crewneck
    "6b1efe003c9a0fc42a0b75cd": "back", // the strut crewneck
    "6b1efe03e6647f0b11033aaa": "back", // beach walk crewneck
    "6b1efe09a10903733e0d7dbc": "back"  // sun's out crewneck
  };

  // Lifestyle photos in merch-photos/: AI scenes with the real artwork laid
  // on, in the thread or ink each color is made with, placed and sized as on
  // the product. `colors` maps each color to the people shown in it, as
  // `<file>-<color-slug>-<who>.webp` (Navy Blue → navy-blue). A product's
  // colors are split between a woman and a man of different races, each in
  // their own scene and pose, so paging through colors does not repeat one
  // backdrop; one-color products show both. No colors means the same photos
  // for every color, `<file>-<who>.webp`, in `order`. When a color has one
  // photo, the card's hover shows the plain product view. Keyed by product
  // id, like VIEW.
  var PHOTO = {
    "6b1cbe8bcf8c3ed42d00dd03": { file: "logo-hoodie", colors: { "White": ["m"], "Heather Grey": ["w"], "Paprika": ["w"], "Mushroom": ["m"], "Navy Blue": ["m"] } },
    "6b1cbe71fe65ec61e60faced": { file: "look-back-hoodie", colors: { "Mushroom": ["m"], "Paprika": ["w"], "Black": ["m"], "Storm": ["m"], "Navy Blue": ["w"] } },
    "6b1cbf9232f8c4fad2021e9e": { file: "embroidered-logo-crewneck", colors: { "Blue Spruce": ["m"], "Terracotta": ["m"], "Butter": ["w"], "Pepper": ["m"], "Chalky Mint": ["w"], "Orchid": ["w"], "Crimson": ["m"] } },
    "6b1cbfac32f8c4fad2021ece": { file: "two-tone-mug", colors: { "Black": ["w"], "Maroon": ["m"], "Light Blue": ["m"], "Pink": ["w"] } },
    "6b1cbfa87771576db509a194": { file: "almond-mug", colors: { "Almond": ["m", "w"] } },
    "6b1cbfa5b0f79b8c1a0a2c49": { file: "cuff-beanie", colors: { "Army": ["m"], "Black": ["w"], "Ecru": ["m"], "Bone": ["w"], "Camel": ["m"], "Orchid": ["w"], "Pink": ["w"] } },
    "6b1cbfa32f6c15917a061abb": { file: "wool-beanie", colors: { "Athletic Heather": ["w"], "Asphalt Heather": ["m"] } },
    "6b1ed6a342f89e3e5601b930": { file: "fisherman-beanie", colors: { "Army": ["w", "m"] } },
    "6b1cb6f932f8c4fad2021411": { file: "embroidered-eyes-cap", colors: { "White": ["m"], "Stone": ["m"], "Khaki": ["m"], "Spruce": ["m"], "Light Blue": ["m"], "Navy": ["w"], "Black": ["w"], "Pink": ["w"], "Cranberry": ["w"] } },
    "6b1cb6fe51a291182e00e5af": { file: "pocket-mirror", order: ["w", "w2"] },
    // made you look. graphic hoodies: Printify's own on-model back shots,
    // so the print is exactly as made, set in a new scene per color
    "6b1efd1a6db1e425240ae252": { file: "lemonade-stand-hoodie", colors: { "White": ["w"], "Flo Blue": ["m"], "Pepper": ["w"] } },
    "6b1efe3942f89e3e5601e9be": { file: "good-day-hoodie", colors: { "White": ["m"], "Flo Blue": ["w"], "Pepper": ["w"] } },
    "6b1efe3e436ab505360a7b12": { file: "road-trip-hoodie", colors: { "White": ["w"], "Flo Blue": ["m"], "Pepper": ["w"] } },
    "6b1efe41d72a6a00350788e4": { file: "the-strut-hoodie", colors: { "White": ["m"], "Flo Blue": ["w"], "Pepper": ["w"] } },
    "6b1efe456db1e425240ae385": { file: "beach-walk-hoodie", colors: { "White": ["w"], "Flo Blue": ["m"], "Pepper": ["w"] } },
    "6b1efe496db1e425240ae38a": { file: "suns-out-hoodie", colors: { "White": ["m"], "Flo Blue": ["w"], "Pepper": ["w"] } }
  };


  // On-model photos for the pieces with no photo set above: Printify
  // renders these for every color, so they lead the gallery and the card
  // whichever color is chosen, a woman and a man. The camera label names
  // the shot. Keyed by product id, like VIEW.
  var MODEL = {
    "6b1cbf7032f8c4fad2021e6e": ["person-5-context", "person-4-front"], // pastel logo tee
    "6b1cbf5332f8c4fad2021e58": ["person-3-back", "person-1-back"],     // back of your head tee
    "6b1cb6fcb0f79b8c1a0a2266": ["person-3-front", "person-2-front"]      // tote bag
  };
  // Size guides: garment measurements laid flat, in inches, from the
  // print providers' charts. Every garment here is unisex. Keyed by
  // product id, like VIEW; a product missing here shows no guide.
  var GARMENT = {
    cc1566: { name: "Comfort Colors 1566 crewneck", tol: "1.5",
      cols: ["Chest width", "Length", "Sleeve"],
      rows: { S: [21, 27.5, 31.5], M: [23, 28.5, 33.5], L: [25, 29.5, 35.3], XL: [26.5, 30.5, 36.8], "2XL": [28, 31.5, 38.3], "3XL": [29.5, 32.5, 39.3] } },
    cc1717: { name: "Comfort Colors 1717 tee", tol: "1.5",
      cols: ["Chest width", "Length", "Sleeve"],
      rows: { S: [18.3, 26.6, 16.3], M: [20.3, 28, 17.8], L: [22, 29.4, 19], XL: [24, 30.8, 20.5], "2XL": [26, 31.6, 21.8], "3XL": [27.8, 32.5, 23.3] } },
    ls19001: { name: "Lane Seven heavyweight hoodie", tol: "1",
      cols: ["Chest width", "Length"],
      rows: { S: [21, 28.5], M: [23, 29.5], L: [24.5, 30.5], XL: [26.5, 31.5], "2XL": [27.5, 32.5], "3XL": [28.5, 33.5] } }
  };
  var SIZES = {
    "6b1cbf9232f8c4fad2021e9e": "cc1566",  // crewneck
    "6b1cbf7032f8c4fad2021e6e": "cc1717",  // pastel logo tee
    "6b1cbf5332f8c4fad2021e58": "cc1717",  // back of your head tee
    "6b1cbe8bcf8c3ed42d00dd03": "ls19001", // logo hoodie
    "6b1cbe71fe65ec61e60faced": "ls19001"  // look back hoodie
  };
  // The guide under the Size menu: unisex note, then the table for the
  // sizes this product sells.
  function sizeGuide(p, sizeOption) {
    var g = GARMENT[SIZES[p.id]];
    if (!g) return null;
    var d = el("details", { class: "shop-size" });
    d.appendChild(el("summary", null, "Size guide"));
    d.appendChild(el("p", null, "Unisex sizes with a relaxed fit, cut like men's sizes. If you usually wear women's sizes, go one size down for a closer fit, or take your usual size for the roomier look in the photos."));
    var t = el("table");
    t.appendChild(el("caption", null, g.name + ", measured flat in inches"));
    var hr = el("tr");
    hr.appendChild(el("th", { scope: "col" }, "Size"));
    g.cols.forEach(function (c) { hr.appendChild(el("th", { scope: "col" }, c)); });
    var thead = el("thead"); thead.appendChild(hr); t.appendChild(thead);
    var tb = el("tbody");
    sizeOption.values.forEach(function (v) {
      var r = g.rows[v.title];
      if (!r) return;
      var tr = el("tr");
      tr.appendChild(el("th", { scope: "row" }, v.title));
      r.forEach(function (n) { tr.appendChild(el("td", null, String(n))); });
      tb.appendChild(tr);
    });
    t.appendChild(tb);
    var wrapT = el("div", { class: "shop-size-table" }); wrapT.appendChild(t);
    d.appendChild(wrapT);
    d.appendChild(el("p", { class: "shop-size-note" }, "Chest width is measured straight across, armpit to armpit. To compare, lay a top that fits you well flat and measure it the same way. Each piece can vary by about " + g.tol + " inch" + (g.tol === "1" ? "" : "es") + "."));
    return d;
  }
  function colorOf(p, variantId) {
    var c = p.options.find(function (o) { return o.type === "color"; });
    var v = p.variants.find(function (x) { return x.id === variantId; });
    if (!c || !v) return null;
    var val = c.values.find(function (x) { return v.options.indexOf(x.id) !== -1; });
    return val ? val.title : null;
  }
  function photosFor(p, variantId) {
    var ph = PHOTO[p.id];
    if (!ph) return [];
    var stem = ph.file, who = ph.order;
    if (ph.colors) {
      var c = colorOf(p, variantId);
      who = ph.colors[c];
      if (!who) return [];
      stem += "-" + c.toLowerCase().replace(/[^a-z0-9]+/g, "-");
    }
    return who.map(function (who) { return { src: "/merch-photos/" + stem + "-" + who + ".webp", variants: [variantId], lifestyle: true }; });
  }

  // ---- helpers ------------------------------------------------------------

  // Every shop picture goes through Netlify's image CDN at the width it is
  // shown at. Printify sends its mockups uncached, so straight from Printify
  // each view is a fresh round trip; through the CDN it is cached near the
  // visitor and arrives as a smaller WebP. Remote hosts are allowed in
  // netlify.toml. Local previews have no CDN and use the source.
  var CDN = !/^(localhost|127\.0\.0\.1)$/.test(location.hostname);
  function px(src, w) {
    if (!CDN || !src) return src;
    return "/.netlify/images?url=" + encodeURIComponent(src) + "&w=" + w + "&fm=webp&q=82";
  }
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
  // the <collection> collection by af." The design part leads; the spec
  // goes under Details; the collection line repeats the breadcrumb.
  // Collection names and "af." can end in a full stop, so they are
  // protected before splitting, and only a stop followed by a space
  // splits ("6.1 oz").
  function splitCopy(text) {
    var t = (text || "").replace(/\s*From the .{1,40}? collection by af\.?\s*$/i, "").trim();
    var names = COLLECTIONS.map(function (c) { return c.name; }).concat(["af."]);
    var safe = t;
    names.forEach(function (nm, i) { safe = safe.split(nm).join("\u0001" + i + "\u0002"); });
    var parts = safe.split(/(?<=[.!?])\s+/);
    var lead = "";
    while (parts.length && lead.length < 50) lead += (lead ? " " : "") + parts.shift();
    function back(s) { return s.replace(/\u0001(\d+)\u0002/g, function (m, i) { return names[i]; }).trim(); }
    return { lead: back(lead), rest: back(parts.join(" ")) };
  }

  // The plain product views worth showing, in order, after the people
  // photos: every side with a design on it, the plain front of a piece
  // whose design is on the back, and the cap's back for its strap. Blank
  // backs, handle-only mug sides, folded and staged shots, close-ups of
  // the label and repeat model shots are left out. Keyed by product id,
  // like VIEW; a product missing here, or whose labels Printify changes,
  // shows every view.
  var GRAPHIC = ["back", "front", "person-1-back", "person-2-front"];
  var KEEP = {
    "6b1cbfac32f8c4fad2021ece": ["right", "left"],                // two-tone mug: wordmark, af.
    "6b1cbfa87771576db509a194": ["right"],                        // almond mug: wordmark and af.
    "6b1cbfa5b0f79b8c1a0a2c49": ["front"],                        // cuff beanie
    "6b1cbfa32f6c15917a061abb": ["front"],                        // wool beanie
    "6b1ed6a342f89e3e5601b930": ["front"],                        // fisherman beanie
    "6b1cbf9232f8c4fad2021e9e": ["front"],                        // crewneck
    "6b1cbf7032f8c4fad2021e6e": ["front", "person-3-left-sleeve"], // pastel logo tee: chest, sleeve
    "6b1cbf5332f8c4fad2021e58": ["back", "front"],                // back of your head tee
    "6b1cbe8bcf8c3ed42d00dd03": ["front"],                        // logo hoodie
    "6b1cbe71fe65ec61e60faced": ["back", "front"],                // look back hoodie
    "6b1cb6fe51a291182e00e5af": ["front"],                        // pocket mirror
    "6b1cb6fcb0f79b8c1a0a2266": ["front"],                        // tote bag
    "6b1cb6f932f8c4fad2021411": ["front", "left", "back"],        // cap: eyes, profile, strap
    // made you look. graphic hoodies and crewnecks: back graphic first,
    // then the af. front, then Printify's on-model shots for fit
    "6b1efd1a6db1e425240ae252": GRAPHIC, "6b1efe3942f89e3e5601e9be": GRAPHIC,
    "6b1efe3e436ab505360a7b12": GRAPHIC, "6b1efe41d72a6a00350788e4": GRAPHIC,
    "6b1efe456db1e425240ae385": GRAPHIC, "6b1efe496db1e425240ae38a": GRAPHIC,
    "6b1efcde64142f35a7037f47": GRAPHIC, "6b1efdfa6db1e425240ae328": GRAPHIC,
    "6b1efdfea10903733e0d7daf": GRAPHIC, "6b1efe003c9a0fc42a0b75cd": GRAPHIC,
    "6b1efe03e6647f0b11033aaa": GRAPHIC, "6b1efe09a10903733e0d7dbc": GRAPHIC
  };
  function camOf(im) { var m = /camera_label=([a-z0-9-]+)$/.exec(im.src); return m ? m[1] : ""; }

  // Printify's views for a variant: the on-model shots, then the people
  // photos, lead; the plain views in KEEP follow.
  function viewsFor(p, variantId, plain) {
    // The size chart image is left out: the size guide shows it as a table.
    var all = p.images.filter(function (im) { return im.variants.indexOf(variantId) !== -1 && !/camera_label=size-chart$/.test(im.src); });
    // Mockups made with Printify's AI mockup tool carry no camera label.
    // They lead, and stand in for the people photos for that colour.
    var ai = all.filter(function (im) { return !camOf(im); });
    all = all.filter(function (im) { return camOf(im); });
    var keep = KEEP[p.id], v = all;
    if (keep) {
      var picked = keep.map(function (cam) { return all.find(function (im) { return camOf(im) === cam; }); }).filter(Boolean);
      if (picked.length) v = picked;
    }
    if (plain) return v.length ? v : ai;
    if (ai.length) return ai.map(function (im) { return Object.assign({}, im, { lifestyle: true }); }).concat(v);
    var lead = [];
    (MODEL[p.id] || []).forEach(function (cam) {
      var im = all.find(function (x) { return camOf(x) === cam; });
      if (im) lead.push(Object.assign({}, im, { lifestyle: true }));
    });
    return lead.concat(photosFor(p, variantId), v);
  }
  function startIndex(p, views) {
    if (views[0] && views[0].lifestyle) return 0;
    var cam = VIEW[p.id];
    if (cam) for (var j = 0; j < views.length; j++) {
      if (views[j].src.indexOf("camera_label=" + cam) !== -1) return j;
    }
    for (var i = 0; i < views.length; i++) if (views[i].isDefault) return i;
    return 0;
  }
  // "Embroidered", "Printed" or "Embroidered + printed", for the badge.
  function makeLabel(p) {
    var m = {};
    (p.decorations || []).forEach(function (d) { m[d.method] = true; });
    if (m.Embroidered && m.Printed) return "Embroidered + printed";
    return m.Embroidered ? "Embroidered" : m.Printed ? "Printed" : "";
  }
  // The photo a card shows on hover: the other side of the piece; failing
  // that, a second lifestyle photo, else the plain product view.
  // Which side of the piece a view shows. Our own lifestyle photos carry
  // no camera: they show the side the card opens on.
  function sideOf(p, im) {
    var c = camOf(im);
    if (c) return /back/.test(c) ? "back" : /front|^person|context|lifestyle|folded/.test(c) ? "front" : null;
    return im.lifestyle ? (VIEW[p.id] === "back" ? "back" : "front") : null;
  }
  function hoverImage(p, variantId) {
    // Hover turns the piece round: a card on the back shows the front, and
    // the other way about, in the plain view when there is one.
    // Garments only: a mug or a beanie has no front and back to turn to.
    var wear = typeOf(p) === "hoodies" || typeOf(p) === "tees";
    var main = wear && cardImage(p, variantId), side = main && sideOf(p, main);
    if (side) {
      var want = side === "back" ? "front" : "back";
      var pool = p.images.filter(function (im) { return im.variants.indexOf(variantId) !== -1 && camOf(im) !== "size-chart"; });
      var hit = pool.find(function (im) { return camOf(im) === want; }) ||
        pool.find(function (im) { return camOf(im) && sideOf(p, im) === want; });
      if (hit) return hit;
    }
    var all = viewsFor(p, variantId);
    if (all[1] && all[1].lifestyle) return all[1];
    if (all[0] && all[0].lifestyle) return cardImage(p, variantId, true);
    var v = viewsFor(p, variantId);
    if (v.length < 2) return null;
    var first = startIndex(p, v);
    function cam(name) {
      for (var i = 0; i < v.length; i++) if (i !== first && v[i].src.indexOf("camera_label=" + name) !== -1) return v[i];
      return null;
    }
    var onFront = v[first].src.indexOf("camera_label=front") !== -1;
    return (onFront ? cam("back") : cam("front")) || v[(first + 1) % v.length];
  }
  function cardImage(p, variantId, plain) {
    var v = viewsFor(p, variantId, plain);
    return v.length ? v[startIndex(p, v)] : p.images[0] || null;
  }
  // Printify lists variants by id, which can open a page on 2XL at the
  // upcharge price with half the colours greyed out. Keep the colour it
  // picks, then take that colour's first size at its lowest price.
  function defaultVariant(p) {
    var d = p.variants.find(function (v) { return v.isDefault; }) || p.variants[0];
    var size = p.options.find(function (o) { return o.type === "size"; });
    var color = colorOption(p);
    if (!size || !d) return d;
    var c = color && d.options.find(function (id) {
      return color.values.some(function (x) { return x.id === id; });
    });
    var same = p.variants.filter(function (v) { return !c || v.options.indexOf(c) !== -1; });
    var lo = Math.min.apply(null, same.map(function (v) { return v.price; }));
    var rank = function (v) {
      for (var i = 0; i < size.values.length; i++) if (v.options.indexOf(size.values[i].id) !== -1) return i;
      return 99;
    };
    return same.filter(function (v) { return v.price === lo; })
      .sort(function (a, b) { return rank(a) - rank(b); })[0] || d;
  }
  function priceLabel(p) {
    var prices = p.variants.map(function (v) { return v.price; });
    var lo = Math.min.apply(null, prices), hi = Math.max.apply(null, prices);
    return lo === hi ? money(lo) : "From " + money(lo);
  }
  function colorOption(p) { return p.options.find(function (o) { return o.type === "color"; }); }

  // ---- collections ----------------------------------------------------------
  // A collection is a Printify tag. To add one: tag its products in
  // Printify, then add a line here with its name and one-line idea. Order
  // here is the order on /merch. Each collection gets its own heading and
  // line on the grid; the page header speaks for the whole shop. Products
  // with no listed tag fall into "More pieces" at the end.
  var COLLECTIONS = [
    { key: "made-you-look", name: "made you look.", tag: "made you look.",
      blurb: "A pair of eyes on everything, and a second look wherever you wear it." }
  ];
  var OTHER = { key: "more", name: "More pieces", tag: null, blurb: "" };
  function collectionOf(p) {
    var tags = (p.tags || []).map(function (t) { return t.toLowerCase(); });
    for (var i = 0; i < COLLECTIONS.length; i++) {
      if (tags.indexOf(COLLECTIONS[i].tag.toLowerCase()) !== -1) return COLLECTIONS[i];
    }
    return OTHER;
  }
  function collectionsPresent() {
    var seen = {};
    catalog.products.forEach(function (p) { seen[collectionOf(p).key] = true; });
    return COLLECTIONS.concat([OTHER]).filter(function (c) { return seen[c.key]; });
  }

  // ---- grid: /merch ---------------------------------------------------------
  // Name, price and colour count under a full-bleed square photo. The
  // description lives on the product page.
  function gridCard(p, idx) {
    var v = defaultVariant(p);
    var img = cardImage(p, v.id);
    var a = el("a", { class: "shop-card", href: "/merch/" + p.slug });
    var fig = el("div", { class: "shop-img" });
    if (img) fig.appendChild(el("img", { src: px(img.src, 800), alt: "", loading: idx < 6 ? "eager" : "lazy", decoding: "async", width: "1200", height: "1200" }));
    // Second photo, shown on hover by CSS: an instant swap, no fade.
    var alt2 = img && hoverImage(p, v.id);
    if (alt2 && alt2.src !== img.src) {
      fig.classList.add("has-alt");
      fig.appendChild(el("img", { class: "shop-img-alt", src: px(alt2.src, 800), alt: "", loading: "lazy", decoding: "async", width: "1200", height: "1200" }));
    }
    var made = makeLabel(p);
    if (made) fig.appendChild(el("span", { class: "shop-made" }, made));
    a.appendChild(fig);
    var body = el("div", { class: "shop-card-body" });
    body.appendChild(el("h3", null, p.name));
    body.appendChild(el("p", { class: "shop-price" }, priceLabel(p)));
    var c = colorOption(p);
    if (c && c.values.length > 1) body.appendChild(el("p", { class: "shop-card-colors" }, c.values.length + " colors"));
    a.appendChild(body);
    return a;
  }

  // Product types for the filter, in menu order. Read from the Printify
  // tags, with the name as a fallback, so a new product files itself.
  var TYPES = [
    { key: "hoodies", label: "Hoodies and crewnecks", re: /hoodie|crewneck|sweatshirt/ },
    { key: "tees", label: "Tees", re: /t-shirt|\btee\b/ },
    { key: "hats", label: "Hats", re: /beanie|\bcap\b|\bhat\b/ },
    { key: "mugs", label: "Mugs", re: /\bmug\b/ },
    { key: "more", label: "Bags and more", re: /./ }
  ];
  function typeOf(p) {
    var t = ((p.tags || []).join(" ") + " " + p.name).toLowerCase();
    for (var i = 0; i < TYPES.length; i++) if (TYPES[i].re.test(t)) return TYPES[i].key;
    return "more";
  }
  // ---- one graphic in several styles ----------------------------------------
  // Each style is its own product and card. A product belongs to a design
  // when its name is the design's name plus a style word; its page links
  // to the design's other styles in one line.
  var DESIGNS = ["lemonade stand", "good day", "road trip", "the strut", "beach walk", "sun's out", "tonal"];
  var STYLES = ["hoodie", "crewneck", "tee"];
  function styleOf(p) { var m = / (hoodie|crewneck|tee)$/.exec(p.name); return m ? m[1] : null; }
  function designOf(p) {
    var s = styleOf(p);
    if (!s) return null;
    var base = p.name.slice(0, -(s.length + 1));
    return DESIGNS.indexOf(base) !== -1 ? base : null;
  }
  // Hoodies before crewnecks where the two share a filter.
  function styleRank(p) { var i = STYLES.indexOf(styleOf(p)); return i === -1 ? STYLES.length : i; }
  function otherStyles(p) {
    var d = designOf(p);
    if (!d) return [];
    return catalog.products.filter(function (x) { return x !== p && designOf(x) === d; })
      .sort(function (a, b) { return STYLES.indexOf(styleOf(a)) - STYLES.indexOf(styleOf(b)); });
  }

  function minPrice(p) {
    return Math.min.apply(null, p.variants.map(function (v) { return v.price; }));
  }

  function renderGrid() {
    var grid = $("[data-shop-grid]");
    var colSel = $("[data-shop-collection]"), typeSel = $("[data-shop-type]"), sortSel = $("[data-shop-sort]"), count = $("[data-shop-count]");
    var params = new URLSearchParams(location.search);
    var cols = collectionsPresent();

    if (typeSel && typeSel.options.length < 2) {
      var present = {};
      catalog.products.forEach(function (p) { present[typeOf(p)] = true; });
      TYPES.forEach(function (t) {
        if (present[t.key]) typeSel.appendChild(el("option", { value: t.key }, t.label));
      });
      // The collection menu appears once there is more than one to choose.
      if (colSel) {
        cols.forEach(function (c) { colSel.appendChild(el("option", { value: c.key }, c.name)); });
        colSel.closest("label").hidden = cols.length < 2;
        if (cols.some(function (c) { return c.key === params.get("collection"); })) colSel.value = params.get("collection");
        colSel.addEventListener("change", renderGrid);
      }
      if (params.get("type") && present[params.get("type")]) typeSel.value = params.get("type");
      if (sortSel && /^(price-asc|price-desc)$/.test(params.get("sort") || "")) sortSel.value = params.get("sort");
      typeSel.addEventListener("change", renderGrid);
      if (sortSel) sortSel.addEventListener("change", renderGrid);
      $("[data-shop-toolbar]").hidden = false;
    }

    var col = colSel ? colSel.value : "", type = typeSel ? typeSel.value : "", sort = sortSel ? sortSel.value : "";
    // Featured: apparel first, then in the menu order above.
    var rank = {};
    TYPES.forEach(function (t, i) { rank[t.key] = i; });
    var list = catalog.products
      .map(function (p, i) { return { p: p, i: i }; })
      .filter(function (x) { return (!col || collectionOf(x.p).key === col) && (!type || typeOf(x.p) === type); })
      .sort(function (a, b) { return rank[typeOf(a.p)] - rank[typeOf(b.p)] || styleRank(a.p) - styleRank(b.p) || a.i - b.i; })
      .map(function (x) { return x.p; });
    if (sort === "price-asc") list = list.slice().sort(function (a, b) { return minPrice(a) - minPrice(b); });
    if (sort === "price-desc") list = list.slice().sort(function (a, b) { return minPrice(b) - minPrice(a); });

    // Keep the choice in the address so a filtered view can be shared.
    if (typeSel) {
      var q = new URLSearchParams();
      if (col) q.set("collection", col);
      if (type) q.set("type", type);
      if (sort) q.set("sort", sort);
      var qs = q.toString();
      history.replaceState(null, "", location.pathname + (qs ? "?" + qs : "") + location.hash);
    }

    if (count) count.textContent = list.length + (list.length === 1 ? " piece" : " pieces");
    grid.textContent = "";
    // Featured order groups the pieces under their collection's heading and
    // line, one collection or several; a price sort is one flat grid.
    if (!sort) {
      grid.classList.add("is-grouped");
      var n = 0;
      cols.forEach(function (c) {
        var items = list.filter(function (p) { return collectionOf(p).key === c.key; });
        if (!items.length) return;
        var head = el("div", { class: "shop-group-head" });
        var txt = el("div", { class: "shop-group-text" });
        txt.appendChild(el("h2", { class: "shop-group-title" }, c.name));
        if (c.blurb) txt.appendChild(el("p", { class: "shop-group-blurb" }, c.blurb));
        head.appendChild(txt);
        if (cols.length > 1 && !col) head.appendChild(el("a", { class: "arrow-link", href: "/merch?collection=" + c.key }, "Only this collection"));
        grid.appendChild(head);
        items.forEach(function (p) { grid.appendChild(gridCard(p, n++)); });
      });
    } else {
      grid.classList.remove("is-grouped");
      list.forEach(function (p, i) { grid.appendChild(gridCard(p, i)); });
    }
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

    var pc = collectionOf(p);
    document.title = p.name + " · " + (pc.tag ? pc.name + " by af." : "Merch by af.");
    var nameEl = $("[data-product-name]");
    nameEl.textContent = "";
    // The page-top emphasis: the last word of the name sits on a tab.
    var words = p.name.split(" ");
    var last = words.pop();
    if (words.length) nameEl.appendChild(document.createTextNode(words.join(" ") + " "));
    nameEl.appendChild(el("span", { class: "tab-em tab-butter" }, last));
    $("[data-crumb-name]").textContent = p.name;
    var crumbCol = $("[data-crumb-collection]");
    if (crumbCol && pc.tag) {
      crumbCol.href = "/merch?collection=" + pc.key;
      crumbCol.textContent = pc.name;
      crumbCol.parentNode.hidden = false;
    }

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
    var cur = 0;
    function showView(i) {
      var im = views[i];
      if (!im) return;
      cur = i;
      main.src = px(im.src, 1200);
      main.classList.toggle("is-photo", !!im.lifestyle);
      var colorName = colorLabel();
      main.alt = p.name + (colorName ? ", " + colorName : "") + ", view " + (i + 1) + " of " + views.length;
      // Tap or click opens the full-screen viewer in main.js at this view,
      // with the rest following in order, so its arrows page through them.
      var link = $("[data-main-link]");
      if (link) {
        var label = p.name + (colorName ? ", " + colorName : "");
        link.href = px(im.src, 2000);
        link.setAttribute("data-caption", label);
        link.setAttribute("data-more", JSON.stringify(views.slice(i + 1).concat(views.slice(0, i)).map(function (x) { return [px(x.src, 2000), label]; })));
      }
      thumbs.querySelectorAll("button").forEach(function (b, k) { b.setAttribute("aria-pressed", k === i ? "true" : "false"); });
    }
    function buildGallery(v) {
      views = viewsFor(p, v.id);
      if (!views.length) views = p.images.slice(0, 1);
      thumbs.textContent = "";
      views.forEach(function (im, i) {
        var li = el("li");
        var b = el("button", { type: "button", class: "shop-thumb", "aria-label": "View " + (i + 1) + " of " + views.length, "aria-pressed": "false" });
        b.appendChild(el("img", { src: px(im.src, 240), alt: "", loading: "lazy", width: "120", height: "120" }));
        b.addEventListener("click", function () { showView(i); });
        li.appendChild(b);
        thumbs.appendChild(li);
      });
      thumbs.hidden = views.length < 2;
      showView(startIndex(p, views));
    }

    // Hover to zoom, for a mouse or trackpad only: the picture scales up
    // under the pointer and follows it. Instant, with no easing: the
    // motion budget is closed, so this is a change of view, not an
    // animation. A sharper copy loads on the first hover of each view and
    // swaps in once it has arrived.
    var frame = main.closest(".shop-main-img");
    var fine = window.matchMedia("(hover: hover) and (pointer: fine)");
    function zoomAt(e) {
      var r = frame.getBoundingClientRect();
      var x = Math.max(0, Math.min(100, (e.clientX - r.left) / r.width * 100));
      var y = Math.max(0, Math.min(100, (e.clientY - r.top) / r.height * 100));
      main.style.transformOrigin = x + "% " + y + "%";
    }
    frame.addEventListener("pointerenter", function (e) {
      if (!fine.matches || e.pointerType !== "mouse" || !views[cur]) return;
      var big = px(views[cur].src, 2000);
      if (main.src.indexOf("w=2000") === -1 && big !== main.src) {
        var pre = new Image(), was = cur;
        pre.onload = function () { if (cur === was) main.src = big; };
        pre.src = big;
      }
      zoomAt(e);
      frame.classList.add("is-zoomed");
    });
    frame.addEventListener("pointermove", function (e) { if (frame.classList.contains("is-zoomed")) zoomAt(e); });
    frame.addEventListener("pointerleave", function () {
      frame.classList.remove("is-zoomed");
      main.style.transformOrigin = "";
    });

    // Copy
    var copy = splitCopy(p.description);
    $("[data-product-lead]").textContent = copy.lead;
    var madeBox = $("[data-product-made]");
    if (madeBox) {
      madeBox.textContent = "";
      var label = makeLabel(p);
      madeBox.hidden = !label;
      if (label) {
        madeBox.appendChild(el("p", { class: "shop-made shop-made-pdp" }, label));
        // Spell out each placement when there is more than one, or a mix.
        if ((p.decorations || []).length > 1) {
          var ul = el("ul", { class: "shop-made-list" });
          p.decorations.forEach(function (d) {
            ul.appendChild(el("li", null, d.where + ": " + d.method.toLowerCase()));
          });
          madeBox.appendChild(ul);
        }
      }
    }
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

    // "Also as a crewneck · $88 or tee · $38": the same graphic in its other styles.
    var sibs = otherStyles(p);
    if (sibs.length) {
      var also = el("p", { class: "shop-also" });
      also.appendChild(document.createTextNode("Also as a "));
      sibs.forEach(function (x, i) {
        if (i) also.appendChild(document.createTextNode(i === sibs.length - 1 ? " or " : ", "));
        also.appendChild(el("a", { href: "/merch/" + x.slug }, styleOf(x) + " · " + money(minPrice(x))));
      });
      fields.appendChild(also);
    }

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
        // Every garment with a size guide is unisex: say so on the label.
        wrap.appendChild(el("span", null, o.name + (o.type === "size" && SIZES[p.id] ? " (unisex)" : "")));
        var sel = el("select", { name: "o" + i });
        o.values.forEach(function (val) {
          var opt = el("option", { value: String(val.id) }, val.title);
          if (val.id === chosen[i]) opt.selected = true;
          sel.appendChild(opt);
        });
        sel.addEventListener("change", function () { chosen[i] = Number(sel.value); sync(); });
        wrap.appendChild(sel);
        fields.appendChild(wrap);
        if (o.type === "size") {
          var guide = sizeGuide(p, o);
          if (guide) fields.appendChild(guide);
        }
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

    // Fetch the opening photo of every other color once the page has
    // settled, so switching color shows a picture already in the cache.
    var warmed = {};
    function warm(src) {
      if (warmed[src]) return;
      warmed[src] = true;
      var im = new Image();
      im.decoding = "async";
      im.src = src;
    }
    setTimeout(function () {
      var seen = {};
      p.variants.forEach(function (x) {
        var c = colorOf(p, x.id) || "";
        if (seen[c]) return;
        seen[c] = true;
        var vs = viewsFor(p, x.id);
        if (vs.length) warm(px(vs[startIndex(p, vs)].src, 1200));
      });
    }, 800);
    // A swatch someone points at or tabs to: fetch all of that color's views.
    fields.querySelectorAll(".shop-swatch input").forEach(function (input) {
      function all() {
        var ci = p.options.findIndex(function (o) { return o.type === "color"; });
        var trial = ids(); trial[ci] = Number(input.value);
        var v = findVariant(p, trial) || p.variants.find(function (x) { return x.options.indexOf(Number(input.value)) !== -1; });
        if (v) viewsFor(p, v.id).forEach(function (im) { warm(px(im.src, 1200)); warm(px(im.src, 240)); });
      }
      input.parentNode.addEventListener("pointerenter", all);
      input.addEventListener("focus", all);
    });

    // Three more pieces from the same collection, starting after this one
    // so every page shows a different set; topped up from the rest.
    var same = catalog.products.filter(function (x) { return collectionOf(x).key === pc.key; });
    var at = same.indexOf(p);
    var ring = same.slice(at + 1).concat(same.slice(0, at));
    var rest = catalog.products.filter(function (x) { return collectionOf(x).key !== pc.key; });
    // The line above already links this design's other styles.
    var own = designOf(p);
    var pick = ring.concat(rest).filter(function (x) { return !own || designOf(x) !== own; }).slice(0, 3);
    var moreName = $("[data-more-name]");
    if (moreName) moreName.textContent = pc.tag ? pc.name : "the shop";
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
    return { p: p, v: v, img: cardImage(p, v.id, true) };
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
      if (info && info.img) li.appendChild(el("img", { src: px(info.img.src, 160), alt: "", width: "72", height: "72", loading: "lazy" }));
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
    var pol = $("[data-bag-policy]");
    if (pol) pol.hidden = !has;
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
