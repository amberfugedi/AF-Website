// Tells Printify that a publish reached the site.
//
// The site reads Printify live, so there is nothing to copy: a product is
// "on the site" the moment it exists. Printify does not know that. After a
// publish it locks the product, and keeps it locked until the store reports
// back, so it cannot be edited. This runs every ten minutes, finds products
// Printify is holding, and reports each as published at its page here.
//
// Scheduled functions do not answer HTTP in production. To run it now:
// Netlify → Functions → shop-publish → Run now.

import { SITE, SHOP_ID, printify, slugFor } from '../lib/shop.mjs';

export const config = { schedule: '*/10 * * * *' };

export default async () => {
  const done = [], failed = [];
  for (let page = 1; page <= 20; page++) {
    const res = await printify(`/shops/${SHOP_ID}/products.json?limit=50&page=${page}`);
    for (const p of res.data || []) {
      if (!p.is_locked) continue;
      try {
        await printify(`/shops/${SHOP_ID}/products/${p.id}/publishing_succeeded.json`, {
          method: 'POST',
          body: { external: { id: p.id, handle: `${SITE}/merch/${slugFor(p.title)}` } },
        });
        done.push(p.id);
      } catch (e) {
        failed.push(`${p.id}: ${e.message}`);
      }
    }
    if (!res.last_page || page >= res.last_page) break;
  }
  console.log(`publish report: ${done.length} confirmed${done.length ? ' (' + done.join(', ') + ')' : ''}`);
  if (failed.length) console.error('publish report failed:\n' + failed.join('\n'));
};
