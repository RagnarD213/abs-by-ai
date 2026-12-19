'use strict';

// Shopify storefront purchases only. Stripe funnel orders already get their own
// confirmation and use a different checkout source. Match the title at purchase,
// not today's catalog title, so removing the backorder label ends new notices.
const opened = '2026-12-19T21:10:00Z';
const variants = new Set(['68915171754306', '68915171787074', '68915171819842']
  .map(id => 'gid://shopify/ProductVariant/' + id));
const query = `query GreensBackorders($q: String!, $after: String) {
  orders(first: 20, query: $q, sortKey: UPDATED_AT, reverse:true, after: $after) {
    pageInfo { hasNextPage endCursor }
    nodes { id name createdAt sourceName tags test cancelledAt displayFinancialStatus email
      lineItems(first: 50) { nodes { title currentQuantity variant { id } } pageInfo { hasNextPage endCursor } }
    }
  }
}`;
const moreLines = `query GreensLines($id:ID!, $after:String!) {
  order(id:$id) { lineItems(first:50,after:$after) {
    nodes { title currentQuantity variant { id } } pageInfo { hasNextPage endCursor }
  } }
}`;

function createStoreNotices({db, shopify, deliver, log=console}) {
  let running = false, initialized = false;
  async function qualifies(order) {
    if (order.test || order.cancelledAt || order.displayFinancialStatus !== 'PAID' ||
        !(Date.parse(order.createdAt) >= Date.parse(opened)) ||
        !['web','shop'].includes(order.sourceName) ||
        order.tags.some(t => /^(aag-|gat-)/i.test(t))) return false;
    let lines = order.lineItems;
    for (;;) {
      if (lines.nodes.some(l => l.currentQuantity > 0 && variants.has(l.variant?.id) &&
          l.title.includes('(Backordered)'))) return true;
      if (!lines.pageInfo.hasNextPage) return false;
      lines = (await shopify(moreLines, {id:order.id,after:lines.pageInfo.endCursor})).order.lineItems;
    }
  }

  // A short database lease covers multiple replicas. The stable provider key also
  // protects a retry if the process stops between email acceptance and DB commit.
  async function notify(order) {
    if (!(await qualifies(order))) return 0;
    if (!order.email) {
      log.warn('Greens backorder: Shopify order has no email', order.name);
      return 0;
    }
    const args = [order.id];
    await db.query(`INSERT INTO shop_greens_notices (order_id, retry_at)
      VALUES ($1, now()) ON CONFLICT (order_id) DO NOTHING`,args);
    const claim = await db.query(`UPDATE shop_greens_notices SET retry_at=now() + interval '5 minutes'
      WHERE order_id=$1 AND sent_at IS NULL AND retry_at<=now() RETURNING order_id`,args);
    if (!claim.rowCount) return 0;
    if (!await deliver(order, 'shop-greens-' + order.id.split('/').pop())) throw Error('Delivery failed');
    await db.query('UPDATE shop_greens_notices SET sent_at=now() WHERE order_id=$1',args);
    return 1;
  }

  return async function checkStoreOrders(now=new Date()) {
    if (running) return;
    running = true;
    try {
      if (!initialized) {
        await db.query(`CREATE TABLE IF NOT EXISTS shop_greens_notices (
          order_id TEXT PRIMARY KEY, retry_at TIMESTAMPTZ NOT NULL, sent_at TIMESTAMPTZ)`);
      }
      const since = new Date(Math.max(Date.parse(opened), now.getTime()-7*86400000)).toISOString();
      const q = "financial_status:paid sku:ROC937* updated_at:>='" + since + "'";
      let after=null, sent=0;
      do {
        const {orders} = await shopify(query, {q,after});
        for (const order of orders.nodes) {
          try { sent += await notify(order); }
          catch { log.error('Greens shipping notice pending retry',order.name); }
        }
        after = orders.pageInfo.hasNextPage ? orders.pageInfo.endCursor : null;
      } while(after);
      if (!initialized || sent) log.log('Shopify Greens backorder check complete, notices sent:',sent);
      initialized = true;
      return sent;
    } finally { running=false; }
  };
}
module.exports = {createStoreNotices};
