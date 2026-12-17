// Shared code for the made you look. shop functions.
//
// No npm dependencies on purpose: the site has no build step and no
// package.json, and Netlify bundles these files as they are. Stripe and
// Printify are both called over plain REST with fetch.
//
// Environment variables (set in Netlify, never in this repo):
//   PRINTIFY_API_TOKEN          Printify personal access token
//   PRINTIFY_SHOP_ID            optional, defaults to the "AF" shop
//   STRIPE_SECRET_KEY           live secret key, sk_live_...
//   STRIPE_SECRET_KEY_TEST      test secret key, sk_test_... (optional)
//   STRIPE_WEBHOOK_SECRET       live endpoint signing secret, whsec_...
//   STRIPE_WEBHOOK_SECRET_TEST  test endpoint signing secret (optional)
//   SHOP_MODE                   "live" or "test". Which Stripe key checkout uses.
//   SHOP_SHIPPING_CENTS         flat US shipping per order, default 800
//   SHOP_AUTOMATIC_TAX          "1" to turn on Stripe Tax (needs Stripe Tax set up)

export const SITE = 'https://www.amberfugedi.com';
export const SHOP_ID = process.env.PRINTIFY_SHOP_ID || '30109143';
export const MAX_LINES = 10;
export const MAX_QTY = 10;

// Stripe's response shape is pinned so a dashboard upgrade cannot move
// shipping_details out from under the webhook.
const STRIPE_VERSION = '2024-06-20';

export function json(body, status = 200, headers = {}) {
  return new Response(JSON.stringify(body), {
    status,
    headers: { 'content-type': 'application/json; charset=utf-8', ...headers },
  });
}

// ---- Printify ---------------------------------------------------------

export async function printify(path, { method = 'GET', body } = {}) {
  const token = process.env.PRINTIFY_API_TOKEN;
  if (!token) throw new Error('PRINTIFY_API_TOKEN is not set');
  const res = await fetch(`https://api.printify.com/v1${path}`, {
    method,
    headers: {
      authorization: `Bearer ${token}`,
      'content-type': 'application/json',
      'user-agent': 'amberfugedi-shop',
    },
    body: body ? JSON.stringify(body) : undefined,
  });
  const text = await res.text();
  const data = text ? JSON.parse(text) : {};
  if (!res.ok) {
    const err = new Error(`Printify ${method} ${path} → ${res.status}: ${text.slice(0, 400)}`);
    err.status = res.status;
    throw err;
  }
  return data;
}

export async function getProduct(id) {
  if (!/^[a-f0-9]{24}$/.test(String(id))) throw new Error('bad product id');
  return printify(`/shops/${SHOP_ID}/products/${id}.json`);
}

// ---- Stripe -----------------------------------------------------------

export function stripeKey(livemode) {
  const key = livemode ? process.env.STRIPE_SECRET_KEY : process.env.STRIPE_SECRET_KEY_TEST;
  if (!key) throw new Error(`Stripe ${livemode ? 'live' : 'test'} secret key is not set`);
  // A live key saved under the test name (or the reverse) would take real
  // money during a rehearsal, or fake money at launch. Refuse it.
  const keyIsLive = /^(sk|rk)_live_/.test(key);
  if (keyIsLive !== livemode) {
    throw new Error(`The ${livemode ? 'live' : 'test'} Stripe key variable holds a ${keyIsLive ? 'live' : 'test'} key`);
  }
  return key;
}

// Stripe takes form encoding with bracketed keys: a[b][0][c]=x.
function encode(obj, prefix, out = []) {
  for (const [k, v] of Object.entries(obj)) {
    if (v === undefined || v === null) continue;
    const key = prefix ? `${prefix}[${k}]` : k;
    if (typeof v === 'object') encode(v, key, out);
    else out.push(`${encodeURIComponent(key)}=${encodeURIComponent(v)}`);
  }
  return out;
}

export async function stripe(path, { method = 'GET', params, livemode = true, idempotencyKey } = {}) {
  const headers = {
    authorization: `Bearer ${stripeKey(livemode)}`,
    'stripe-version': STRIPE_VERSION,
  };
  let body;
  if (params) {
    headers['content-type'] = 'application/x-www-form-urlencoded';
    body = encode(params).join('&');
  }
  if (idempotencyKey) headers['idempotency-key'] = idempotencyKey;
  const res = await fetch(`https://api.stripe.com/v1${path}`, { method, headers, body });
  const data = await res.json();
  if (!res.ok) {
    const err = new Error(`Stripe ${method} ${path} → ${res.status}: ${data?.error?.message || ''}`);
    err.status = res.status;
    throw err;
  }
  return data;
}

// Stripe-Signature: t=<unix>,v1=<hex>[,v1=<hex>...]
// The signed payload is `${t}.${rawBody}`, HMAC-SHA256 with the
// endpoint's signing secret. Test mode has its OWN secret, so both are
// tried; the one that matches says which mode the event came from.
export async function verifyStripeSignature(rawBody, header, toleranceSec = 300) {
  if (!header) return null;
  const t = Number(header.match(/(?:^|,)t=(\d+)/)?.[1]);
  const sigs = [...header.matchAll(/(?:^|,)v1=([a-f0-9]+)/g)].map((m) => m[1]);
  if (!t || !sigs.length) return null;
  if (Math.abs(Date.now() / 1000 - t) > toleranceSec) return null;

  const { createHmac, timingSafeEqual } = await import('node:crypto');
  const secrets = [
    ['live', process.env.STRIPE_WEBHOOK_SECRET],
    ['test', process.env.STRIPE_WEBHOOK_SECRET_TEST],
  ].filter(([, s]) => s);

  for (const [mode, secret] of secrets) {
    const expected = Buffer.from(createHmac('sha256', secret).update(`${t}.${rawBody}`).digest('hex'));
    for (const sig of sigs) {
      const given = Buffer.from(sig);
      if (given.length === expected.length && timingSafeEqual(given, expected)) return mode;
    }
  }
  return null;
}

// ---- Catalog ----------------------------------------------------------

// Every product title starts with the collection name. The page heading
// already says it, so the display name drops it; the slug for the
// product's own page (/merch/<slug>) is made from what is left.
const COLLECTION_PREFIX = /^made you look\.\s*/i;
export function displayName(title = '') {
  return title.replace(COLLECTION_PREFIX, '').trim() || title;
}
export function slugFor(title = '') {
  return displayName(title).toLowerCase()
    .normalize('NFKD').replace(/[\u0300-\u036f]/g, '')
    .replace(/[^a-z0-9]+/g, '-').replace(/^-+|-+$/g, '').slice(0, 60) || 'item';
}

// Where each design sits and how it is made, from Printify's print
// areas: embroidery is "Embroidered"; dtg, dye-sublimation and uv are
// all "Printed". Only placements that carry an image count.
const PLACES = {
  front: 'Front', back: 'Back', front_center_chest: 'Chest', front_left_chest: 'Left chest',
  left_sleeve: 'Left sleeve', right_sleeve: 'Right sleeve', left_sleeve_embroidery: 'Left sleeve',
  right_sleeve_embroidery: 'Right sleeve', front_embroidery: 'Front', back_embroidery: 'Back',
  large_center_embroidery: 'Front', back_hat_embroidery: 'Back', left_hat_embroidery: 'Left side',
  right_hat_embroidery: 'Right side',
};
export function decorationsOf(p) {
  const seen = new Map();
  for (const area of p.print_areas || []) {
    for (const ph of area.placeholders || []) {
      if (!ph.images?.length) continue;
      const method = /embroid/i.test(ph.decoration_method || ph.position) ? 'Embroidered' : 'Printed';
      const where = PLACES[ph.position] || ph.position.replace(/_/g, ' ').replace(/^./, (c) => c.toUpperCase());
      seen.set(`${where}|${method}`, { where, method });
    }
  }
  return [...seen.values()];
}

// A variant's options as a buyer reads them: colour first, then size,
// with "One size" left out. Printify's own titles put size first on some
// products ("S / Blossom") and colour first on others.
export function variantLabel(p, v) {
  const rank = (o) => (o.type === 'color' ? 0 : o.type === 'size' ? 1 : 2);
  const parts = [...(p.options || [])].sort((a, b) => rank(a) - rank(b))
    .map((o) => o.values.find((x) => (v.options || []).includes(x.id))?.title)
    .filter((t) => t && !/^one size$/i.test(t));
  return parts.join(' / ') || v.title;
}

// The public shape of one product: what the shop page needs and nothing
// else. Cost (what Printify charges Amber) is deliberately dropped.
export function publicProduct(p) {
  const enabled = (p.variants || []).filter((v) => v.is_enabled !== false && v.is_available !== false);
  const used = new Set(enabled.flatMap((v) => v.options));
  const options = (p.options || []).map((o) => ({
    name: o.type === 'color' ? 'Color' : o.type === 'size' ? 'Size' : o.name,
    type: o.type,
    values: o.values.filter((v) => used.has(v.id)).map((v) => ({ id: v.id, title: v.title, hex: v.colors?.[0] })),
  })).filter((o) => o.values.length)
    // Colour first: it changes the picture, so it is the first choice made.
    .sort((a, b) => (b.type === 'color') - (a.type === 'color'));

  const images = (p.images || [])
    .filter((im) => im.is_selected_for_publishing !== false)
    .map((im) => ({ src: im.src, variants: im.variant_ids, position: im.position, isDefault: !!im.is_default }));

  return {
    id: p.id,
    title: p.title,
    name: displayName(p.title),
    slug: slugFor(p.title),
    description: p.description?.replace(/<[^>]+>/g, '') || '',
    decorations: decorationsOf(p),
    tags: Array.isArray(p.tags) ? p.tags.filter((t) => typeof t === 'string').slice(0, 20) : [],
    options,
    variants: enabled.map((v) => ({ id: v.id, title: variantLabel(p, v), price: v.price, options: v.options, isDefault: !!v.is_default })),
    images,
  };
}
