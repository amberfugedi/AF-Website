// GET /api/shop/catalog[?tag=<printify tag>]
// With a tag, only products carrying that Printify tag: one collection.
// The made you look. collection, read live from Printify so the page can
// never show a price or colour that checkout would then refuse. Only
// visible products are listed. Cached at the edge for five minutes.

import { printify, publicProduct, json, SHOP_ID } from '../lib/shop.mjs';

export default async (req) => {
  const tag = new URL(req.url).searchParams.get('tag');
  try {
    const all = [];
    for (let page = 1; page <= 5; page++) {
      const res = await printify(`/shops/${SHOP_ID}/products.json?limit=50&page=${page}`);
      all.push(...(res.data || []));
      if (!res.last_page || page >= res.last_page) break;
    }
    const products = all.filter((p) => p.visible !== false && !p.is_deleted)
      .filter((p) => !tag || (p.tags || []).includes(tag)).map(publicProduct)
      .filter((p) => p.variants.length);
    return json({
      products,
      shipping: Number(process.env.SHOP_SHIPPING_CENTS || 800),
      tax: process.env.SHOP_AUTOMATIC_TAX === '1',
      mode: (process.env.SHOP_MODE || 'test') === 'live' ? 'live' : 'test',
    }, 200, {
      'cache-control': 'public, max-age=60',
      'netlify-cdn-cache-control': 'public, s-maxage=300, stale-while-revalidate=600',
    });
  } catch (err) {
    console.error(err);
    return json({ error: 'The shop could not load right now.' }, 502);
  }
};

export const config = { path: '/api/shop/catalog' };
