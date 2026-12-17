// POST /api/shop/webhook   (Stripe → here → Printify)
//
// On checkout.session.completed for a paid merch session, creates the
// order in Printify and sends it to production.
//
// - Signature is checked against the live AND the test signing secret.
// - TEST-mode events create the Printify order but never send it to
//   production, so a rehearsal costs nothing. Delete it in Printify after.
// - Sessions without metadata.kind = "merch" are ignored, so the course's
//   payment link can share the Stripe account without being touched.
// - Retries are safe: the Printify order id is written back to the
//   PaymentIntent, and a session that already has one is skipped.
// - Any failure returns 500, so Stripe retries for up to three days.

import { verifyStripeSignature, stripe, printify, json, SHOP_ID } from '../lib/shop.mjs';

export default async (req) => {
  if (req.method !== 'POST') return json({ error: 'POST only' }, 405);

  const raw = await req.text();
  const mode = await verifyStripeSignature(raw, req.headers.get('stripe-signature'));
  if (!mode) return json({ error: 'Bad signature' }, 400);

  const event = JSON.parse(raw);
  if (!['checkout.session.completed', 'checkout.session.async_payment_succeeded'].includes(event.type)) {
    return json({ ignored: event.type });
  }

  const livemode = !!event.livemode;
  if ((mode === 'live') !== livemode) return json({ error: 'Mode mismatch' }, 400);

  const s = event.data.object;
  if (s.metadata?.kind !== 'merch') return json({ ignored: 'not merch' });
  if (s.payment_status !== 'paid') return json({ ignored: `payment ${s.payment_status}` });

  try {
    const pi = await stripe(`/payment_intents/${s.payment_intent}`, { livemode });
    if (pi.metadata?.printify_order_id) {
      // Already created. If an earlier attempt died between creating it
      // and sending it to production, finish that step now.
      const id = pi.metadata.printify_order_id;
      if (livemode) {
        const existing = await printify(`/shops/${SHOP_ID}/orders/${id}.json`);
        if (['pending', 'on-hold'].includes(existing.status)) {
          await printify(`/shops/${SHOP_ID}/orders/${id}/send_to_production.json`, { method: 'POST' });
        }
      }
      return json({ ok: true, duplicate: true, order: id });
    }

    const ship = s.shipping_details || s.collected_information?.shipping_details;
    const cust = s.customer_details || {};
    if (!ship?.address) throw new Error(`session ${s.id} has no shipping address`);

    const [first, ...rest] = (ship.name || cust.name || '').trim().split(/\s+/);
    const a = ship.address;
    const items = JSON.parse(s.metadata.items || '[]');
    if (!items.length) throw new Error(`session ${s.id} has no items`);

    const order = await printify(`/shops/${SHOP_ID}/orders.json`, {
      method: 'POST',
      body: {
        external_id: s.id,
        label: `${livemode ? '' : 'TEST '}Stripe ${s.id.slice(-10)}`,
        line_items: items.map(([product_id, variant_id, quantity]) => ({ product_id, variant_id, quantity })),
        shipping_method: 1,
        is_printify_express: false,
        is_economy_shipping: false,
        send_shipping_notification: true,
        address_to: {
          first_name: first || 'Customer',
          last_name: rest.join(' ') || '-',
          email: cust.email || '',
          phone: cust.phone || '',
          country: a.country,
          region: a.state || '',
          address1: a.line1 || '',
          address2: a.line2 || '',
          city: a.city || '',
          zip: a.postal_code || '',
        },
      },
    });

    // Record the order before production, so a retry after this point
    // cannot create a second one.
    await stripe(`/payment_intents/${pi.id}`, {
      method: 'POST',
      livemode,
      params: { metadata: { printify_order_id: order.id } },
    });

    if (livemode) {
      await printify(`/shops/${SHOP_ID}/orders/${order.id}/send_to_production.json`, { method: 'POST' });
    }

    console.log(`printify order ${order.id} for ${s.id} (${livemode ? 'live, sent to production' : 'TEST, on hold'})`);
    return json({ ok: true, order: order.id, production: livemode });
  } catch (err) {
    console.error(err);
    return json({ error: 'Order not placed; Stripe will retry.' }, 500);
  }
};

export const config = { path: '/api/shop/webhook' };
