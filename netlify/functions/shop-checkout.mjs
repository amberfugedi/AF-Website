// POST /api/shop/checkout   { items: [{ product, variant, qty }] }
// Opens a Stripe Checkout Session and returns its URL.
//
// Nothing the browser sends is trusted except the ids and quantities:
// every price, title and image is re-read from Printify here, and a
// variant that is disabled or unavailable is refused.

import { getProduct, stripe, json, SITE, MAX_LINES, MAX_QTY, variantLabel } from '../lib/shop.mjs';

// Stripe Tax product codes. Clothing (tees, hoodies, the crewneck, the
// beanies) is taxed differently from general goods in several states.
const CLOTHING = ['t-shirt', 'hoodie', 'crewneck', 'sweatshirt', 'beanie'];
function taxCode(p) {
  const tags = (p.tags || []).map((t) => String(t).toLowerCase());
  return tags.some((t) => CLOTHING.includes(t)) ? 'txcd_30011000' : 'txcd_99999999';
}

export default async (req) => {
  if (req.method !== 'POST') return json({ error: 'POST only' }, 405);

  let items, page;
  try {
    ({ items, page } = await req.json());
  } catch {
    return json({ error: 'Bad request' }, 400);
  }
  if (!Array.isArray(items) || !items.length || items.length > MAX_LINES) {
    return json({ error: `Your bag needs between 1 and ${MAX_LINES} items.` }, 400);
  }

  // Stripe sends the buyer back to the page they bought from. Only /merch
  // and /merch/<slug> are accepted, so this cannot become an open redirect.
  page = /^\/merch(\/[a-z0-9-]{1,60})?$/.test(page || '') ? page : '/merch';

  const livemode = (process.env.SHOP_MODE || 'test') === 'live';
  const lines = [];
  const cache = new Map();

  try {
    for (const it of items) {
      const qty = Math.trunc(Number(it.qty));
      const variantId = Math.trunc(Number(it.variant));
      if (!(qty >= 1 && qty <= MAX_QTY) || !variantId) return json({ error: 'Bad quantity or option.' }, 400);

      if (!cache.has(it.product)) cache.set(it.product, await getProduct(it.product));
      const p = cache.get(it.product);
      const v = (p.variants || []).find((x) => x.id === variantId);
      if (!p.visible || !v || v.is_enabled === false || v.is_available === false) {
        return json({ error: `${p.title || 'One item'} is no longer available in that option.` }, 409);
      }
      const image = (p.images || []).find((im) => im.variant_ids?.includes(v.id) && im.is_default)
        || (p.images || []).find((im) => im.variant_ids?.includes(v.id));
      lines.push({ p, v, qty, image: image?.src });
    }
  } catch (err) {
    console.error(err);
    return json({ error: 'The shop could not check that item right now.' }, 502);
  }

  // The webhook rebuilds the Printify order from this. Metadata values cap
  // at 500 characters; ten lines of [24-char id, variant, qty] fit.
  const itemsMeta = JSON.stringify(lines.map(({ p, v, qty }) => [p.id, v.id, qty]));

  const params = {
    mode: 'payment',
    // Codes are created in Stripe (Product catalog → Coupons → Promotion
    // codes); Checkout shows the field.
    allow_promotion_codes: 'true',
    // Shown above the Pay button: the policy is agreed where money changes hands.
    custom_text: {
      submit: { message: 'All sales are final. Every piece is made to order, so there are no returns, exchanges or refunds. Damaged or misprinted pieces are replaced: email amberfugedi@gmail.com within 30 days of delivery.' },
    },
    success_url: `${SITE}${page}?order=placed`,
    cancel_url: `${SITE}${page}`,
    billing_address_collection: 'auto',
    shipping_address_collection: { allowed_countries: { 0: 'US' } },
    phone_number_collection: { enabled: 'true' },
    shipping_options: {
      0: {
        shipping_rate_data: {
          type: 'fixed_amount',
          display_name: 'Standard shipping',
          tax_behavior: 'exclusive',
          tax_code: 'txcd_92010001', // shipping
          fixed_amount: { amount: String(Number(process.env.SHOP_SHIPPING_CENTS || 800)), currency: 'usd' },
          delivery_estimate: {
            minimum: { unit: 'business_day', value: 5 },
            maximum: { unit: 'business_day', value: 12 },
          },
        },
      },
    },
    metadata: { kind: 'merch', items: itemsMeta },
    payment_intent_data: { metadata: { kind: 'merch' } },
    line_items: Object.fromEntries(lines.map(({ p, v, qty, image }, i) => [i, {
      quantity: String(qty),
      price_data: {
        currency: 'usd',
        unit_amount: String(v.price),
        // Prices are before tax; Stripe Tax adds it on top when it is on.
        tax_behavior: 'exclusive',
        product_data: {
          name: p.title,
          description: variantLabel(p, v),
          tax_code: taxCode(p),
          images: image ? { 0: image } : undefined,
          metadata: { printify_product: p.id, printify_variant: String(v.id) },
        },
      },
    }])),
  };
  if (process.env.SHOP_AUTOMATIC_TAX === '1') params.automatic_tax = { enabled: 'true' };

  try {
    const session = await stripe('/checkout/sessions', { method: 'POST', params, livemode });
    return json({ url: session.url });
  } catch (err) {
    console.error(err);
    // In test mode the reason goes back too, so a broken setup (a missing or
    // wrong key, a parameter Stripe rejects) can be read from the browser.
    // Live mode keeps it to the logs.
    return json({
      error: 'Checkout could not open right now. Nothing has been charged.',
      ...(livemode ? {} : { reason: String(err.message || err).slice(0, 300) }),
    }, 502);
  }
};

export const config = { path: '/api/shop/checkout' };
