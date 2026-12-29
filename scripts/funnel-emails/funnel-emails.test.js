'use strict';

const assert = require('assert');
const { createFunnelEmails, loadCatalog } = require('../../funnel-emails');

// Lightweight in-memory Postgres mock implementing the exact queries used by funnel-emails.js
function createMockDb() {
  const tables = {
    meta: new Map(),
    gat_orders: [],
    gat_subscriptions: [],
    aag_orders: [],
    aag_subscriptions: [],
    carts: new Map(),
    deliveries: new Map(),
    suppressions: new Set(),
  };

  async function query(sql, params = []) {
    const s = sql.replace(/\s+/g, ' ').trim();
    if (s.startsWith('CREATE TABLE') || s.startsWith('CREATE INDEX')) return { rows: [], rowCount: 0 };

    if (s.startsWith('INSERT INTO funnel_email_meta')) {
      if (!tables.meta.has(params[0])) tables.meta.set(params[0], params[1]);
      return { rows: [], rowCount: 1 };
    }
    if (s.startsWith('SELECT activated_at FROM funnel_email_meta')) {
      return { rows: [{ activated_at: tables.meta.get(params[0]) }], rowCount: 1 };
    }

    if (s.startsWith('SELECT 1 FROM funnel_email_suppressions')) {
      const [email, scope, brand] = params;
      const hit = [...tables.suppressions].some(k => {
        const [e, sc, b] = k.split('|');
        return e === email && (sc === scope || sc === 'all') && (b === brand || b === 'all');
      });
      return { rows: hit ? [{ '?column?': 1 }] : [], rowCount: hit ? 1 : 0 };
    }
    if (s.startsWith('INSERT INTO funnel_email_suppressions')) {
      tables.suppressions.add(`${params[0]}|${params[1]}|${params[2]}`);
      return { rows: [], rowCount: 1 };
    }

    if (s.startsWith('SELECT 1 FROM gat_orders') || s.startsWith('SELECT 1 FROM aag_orders')) {
      const arr = s.includes('gat_orders') ? tables.gat_orders : tables.aag_orders;
      const [mode, email, since] = params;
      const hit = arr.some(o => o.mode === mode && o.email.toLowerCase() === email && o.status === 'paid' && new Date(o.paid_at) >= new Date(since));
      return { rows: hit ? [{ '?column?': 1 }] : [], rowCount: hit ? 1 : 0 };
    }

    if (s.startsWith('SELECT id, status FROM funnel_abandoned_carts')) {
      const [brand, mode, email, since] = params;
      const found = [...tables.carts.values()]
        .filter(c => c.brand === brand && c.mode === mode && c.email.toLowerCase() === email && new Date(c.created_at) >= new Date(since))
        .sort((a, b) => new Date(b.created_at) - new Date(a.created_at));
      return { rows: found.slice(0, 1), rowCount: found.length ? 1 : 0 };
    }

    if (s.startsWith('INSERT INTO funnel_abandoned_carts')) {
      const [id, brand, mode, email, first_name, option, resume_url, next_at, created_at, updated_at] = params;
      if (!tables.carts.has(id)) {
        tables.carts.set(id, { id, brand, mode, email, first_name, option, resume_url, status: 'open', step: 0, next_at, created_at, updated_at: updated_at || created_at });
      }
      return { rows: [], rowCount: 1 };
    }

    if (s.startsWith('SELECT * FROM funnel_abandoned_carts')) {
      const [brand, mode, now] = params;
      const found = [...tables.carts.values()]
        .filter(c => c.brand === brand && c.mode === mode && c.status === 'open' && new Date(c.next_at) <= new Date(now));
      return { rows: found, rowCount: found.length };
    }

    if (s.startsWith('UPDATE funnel_abandoned_carts SET status =')) {
      const statusMatch = s.match(/status = '([^']+)'/);
      const status = statusMatch[1];
      if (s.includes('WHERE id = $1')) {
        const c = tables.carts.get(params[0]);
        if (c) { c.status = status; c.updated_at = params[1]; }
      } else if (s.includes('WHERE brand = $1 AND lower(email) = $2')) {
        for (const c of tables.carts.values()) {
          if (c.brand === params[0] && c.email.toLowerCase() === params[1] && c.status === 'open') c.status = status;
        }
      }
      return { rows: [], rowCount: 1 };
    }

    if (s.startsWith('UPDATE funnel_abandoned_carts SET step = 3')) {
      const c = tables.carts.get(params[0]);
      if (c) { c.step = 3; c.status = 'completed'; c.updated_at = params[1]; }
      return { rows: [], rowCount: 1 };
    }
    if (s.startsWith('UPDATE funnel_abandoned_carts SET step = $2')) {
      const c = tables.carts.get(params[0]);
      if (c) { c.step = params[1]; c.next_at = params[2]; c.updated_at = params[3]; }
      return { rows: [], rowCount: 1 };
    }

    if (s.includes('FROM gat_orders o WHERE') || s.includes('FROM aag_orders o WHERE')) {
      const isGat = s.includes('gat_orders');
      const arr = isGat ? tables.gat_orders : tables.aag_orders;
      const [mode, activatedAt, cutoff, brand, recentSince] = params;
      const found = arr.filter(o =>
        o.mode === mode && ['pending', 'expired'].includes(o.status) &&
        new Date(o.created_at) >= new Date(activatedAt) && new Date(o.created_at) <= new Date(cutoff) &&
        !arr.some(p => p.mode === mode && p.email.toLowerCase() === o.email.toLowerCase() && p.status === 'paid' && new Date(p.paid_at).getTime() >= new Date(o.created_at).getTime() - 3600000) &&
        ![...tables.carts.values()].some(c => c.brand === brand && c.mode === mode && c.email.toLowerCase() === o.email.toLowerCase() && new Date(c.created_at) >= new Date(recentSince))
      );
      return { rows: found, rowCount: found.length };
    }

    if (s.includes('LEFT JOIN gat_subscriptions') || s.includes('LEFT JOIN aag_subscriptions')) {
      const isGat = s.includes('gat_orders');
      const orders = isGat ? tables.gat_orders : tables.aag_orders;
      const subs = isGat ? tables.gat_subscriptions : tables.aag_subscriptions;
      const [mode, activatedAt, windowStart] = params;
      const found = orders
        .filter(o => o.mode === mode && o.status === 'paid' && o.paid_at && new Date(o.paid_at) >= new Date(activatedAt) && new Date(o.paid_at) >= new Date(windowStart))
        .map(o => {
          const sub = subs.find(x => x.order_id === o.id);
          return { ...o, canceled_at: sub ? sub.canceled_at : null, sub_replaced: !isGat && !!(sub && sub.replaced_at) };
        });
      return { rows: found, rowCount: found.length };
    }

    if (s.startsWith('SELECT sent_at, blocked FROM funnel_email_deliveries')) {
      const d = tables.deliveries.get(params[0]);
      return { rows: d ? [{ sent_at: d.sent_at, blocked: d.blocked }] : [], rowCount: d ? 1 : 0 };
    }
    if (s.startsWith('SELECT sent_at FROM funnel_email_deliveries')) {
      const d = tables.deliveries.get(params[0]);
      return { rows: (d && d.sent_at) ? [{ sent_at: d.sent_at }] : [], rowCount: (d && d.sent_at) ? 1 : 0 };
    }
    if (s.startsWith('INSERT INTO funnel_email_deliveries')) {
      const [send_key, brand, sequence, step_id, recipient_email, ref_id, payload] = params;
      if (!tables.deliveries.has(send_key)) {
        tables.deliveries.set(send_key, { send_key, brand, sequence, step_id, recipient_email, ref_id, payload: JSON.parse(payload), lease_until: null, first_attempt_at: null, sent_at: null, provider_id: null, blocked: false, last_error: null });
      }
      return { rows: [], rowCount: 1 };
    }
    if (s.startsWith('UPDATE funnel_email_deliveries SET lease_until')) {
      const [send_key, lease_until, now] = params;
      const d = tables.deliveries.get(send_key);
      if (!d || d.sent_at || d.blocked) return { rows: [], rowCount: 0 };
      if (d.lease_until && new Date(d.lease_until) >= new Date(now)) return { rows: [], rowCount: 0 };
      d.lease_until = lease_until;
      if (!d.first_attempt_at) d.first_attempt_at = now;
      return { rows: [d], rowCount: 1 };
    }
    if (s.startsWith('UPDATE funnel_email_deliveries SET sent_at')) {
      const d = tables.deliveries.get(params[0]);
      if (d) { d.sent_at = params[1]; d.provider_id = params[2]; d.last_error = null; }
      return { rows: [], rowCount: 1 };
    }
    if (s.startsWith('UPDATE funnel_email_deliveries SET last_error')) {
      const d = tables.deliveries.get(params[0]);
      if (d) d.last_error = params[1];
      return { rows: [], rowCount: 1 };
    }
    if (s.startsWith('UPDATE funnel_email_deliveries SET blocked')) {
      const d = tables.deliveries.get(params[0]);
      if (d) { d.blocked = true; d.last_error = params[1]; }
      return { rows: [], rowCount: 1 };
    }

    throw new Error('Unhandled SQL in mock: ' + s);
  }

  return { query, tables };
}

async function runTests() {
  // 1. Catalog verification: 20 emails, zero dashes, zero billing reminders
  const cat = loadCatalog();
  assert.strictEqual(cat.list.length, 20, 'Expected 20 emails in catalog');
  for (const e of cat.list) {
    const joined = [e.subject, e.preview_text, ...e.body_paragraphs, e.ps_line || ''].join('\n');
    assert.ok(!/[—–]/.test(joined), `Em/en dash found in ${e.id}`);
    assert.ok(!/first_charge_date|ships in 7 days|about to be billed|heads-up email|7-day heads-up/i.test(joined), `Billing reminder found in ${e.id}`);
  }

  // 2. All flags OFF -> complete no-op
  const dbOff = createMockDb();
  let calls = [];
  const mockFetch = async (url, init) => {
    calls.push({ url, headers: init.headers, body: JSON.parse(init.body) });
    return { ok: true, status: 200, json: async () => ({ id: 're_' + calls.length }) };
  };
  const offMod = createFunnelEmails({
    db: dbOff, dbReady: Promise.resolve(), fetchImpl: mockFetch,
    env: { GAT_STRIPE_SECRET_KEY: 'sk_live_x', AAG_STRIPE_SECRET_KEY: 'sk_live_y', GAT_RESEND_API_KEY: 're_key' },
  });
  const offRes = await offMod.sweep(new Date('2026-12-30T12:00:00Z'));
  assert.strictEqual(offRes.skipped, true, 'All flags off should skip sweep');
  assert.strictEqual(offMod.day0Email('gat', { id: 'o1', first_name: 'Mark' }, 'first', '#1001'), null);
  assert.strictEqual(calls.length, 0);

  // 3. Enabled live mode: Day 0, Days 3..27, activation barrier, AAG backorder shift, cancellation suppression, cart recovery + paid suppression
  const db = createMockDb();
  calls = [];
  const start = new Date('2026-12-30T00:00:00Z');
  const mod = createFunnelEmails({
    db, dbReady: Promise.resolve(), fetchImpl: mockFetch,
    log: { log() {}, warn() {}, error() {} },
    env: {
      GAT_STRIPE_SECRET_KEY: 'sk_live_x',
      AAG_STRIPE_SECRET_KEY: 'sk_live_y',
      GAT_RESEND_API_KEY: 're_key',
      GAT_LINK_SECRET: 'secret-gat-123',
      AAG_LINK_SECRET: 'secret-aag-123',
      GAT_RETENTION_EMAILS_ENABLED: 'true',
      GAT_CART_RECOVERY_ENABLED: 'true',
      AAG_RETENTION_EMAILS_ENABLED: 'true',
      AAG_CART_RECOVERY_ENABLED: 'true',
      AAG_TRIAL_DAYS: '60',
      AAG_BACKORDER_DELAY: '4 to 6 weeks',
      FUNNEL_EMAIL_START_AT: start.toISOString(),
    },
  });

  // Day 0 renders cleanly with zero billing reminder and proper backorder note on AAG
  const gatD0 = mod.day0Email('gat', { id: 'o_gat1', first_name: 'Mark' }, 'first', '#1042');
  assert.ok(gatD0 && gatD0.html.includes('#1042') && gatD0.html.includes('SIXPACKABS.COM') && !/first_charge_date|7 days before/i.test(gatD0.html));
  const aagD0 = mod.day0Email('aag', { id: 'o_aag1', first_name: 'Alex' }, 'first', '#2084', { backorderDelay: '4 to 6 weeks' });
  assert.ok(aagD0 && aagD0.html.includes('4 to 6 weeks') && !/first_charge_date|7 days before/i.test(aagD0.html));

  // Historical order BEFORE activation barrier MUST NOT receive emails
  db.tables.gat_orders.push({ id: 'old_order', mode: 'live', option: 'trial', status: 'paid', email: 'old@buyer.com', first_name: 'Old', paid_at: new Date('2026-12-20T00:00:00Z'), created_at: new Date('2026-12-20T00:00:00Z') });
  // Active GAT order after activation
  db.tables.gat_orders.push({ id: 'new_gat', mode: 'live', option: 'trial', status: 'paid', email: 'mark@buyer.com', first_name: 'Mark', paid_at: new Date('2026-12-30T01:00:00Z'), created_at: new Date('2026-12-30T01:00:00Z') });
  // Cancelled GAT order after activation (must be suppressed)
  db.tables.gat_orders.push({ id: 'cancel_gat', mode: 'live', option: 'trial', status: 'paid', email: 'cancel@buyer.com', first_name: 'Bob', paid_at: new Date('2026-12-30T01:00:00Z'), created_at: new Date('2026-12-30T01:00:00Z') });
  db.tables.gat_subscriptions.push({ order_id: 'cancel_gat', canceled_at: new Date('2026-12-31T00:00:00Z') });
  // Active AAG order under 60-day backorder mode (Day 3 shifts to Day 33!)
  db.tables.aag_orders.push({ id: 'new_aag', mode: 'live', option: 'trial', status: 'paid', email: 'alex@buyer.com', first_name: 'Alex', paid_at: new Date('2026-12-30T01:00:00Z'), created_at: new Date('2026-12-30T01:00:00Z') });

  // Day 3 sweep: Mark gets gat-post-2, Old & Bob get nothing, Alex gets nothing yet (backorder shift +30d!)
  await mod.sweep(new Date('2027-01-02T02:00:00Z'));
  assert.strictEqual(calls.length, 1, 'Only Mark should receive Day 3 email');
  assert.strictEqual(calls[0].body.to[0], 'mark@buyer.com');
  assert.strictEqual(calls[0].headers['Idempotency-Key'], 'gat/post/step2/new_gat');

  // Re-running same sweep must NOT duplicate
  await mod.sweep(new Date('2027-01-02T03:00:00Z'));
  assert.strictEqual(calls.length, 1, 'Idempotency must block duplicate sends');

  // Day 33 sweep: Alex gets aag-post-2 now!
  await mod.sweep(new Date('2027-02-01T02:00:00Z'));
  const aagCalls = calls.filter(c => c.body.to[0] === 'alex@buyer.com');
  assert.strictEqual(aagCalls.length, 1, 'AAG backorder buyer should get Day 3 email around Day 33');
  assert.strictEqual(aagCalls[0].headers['Idempotency-Key'], 'aag/post/step2/new_aag');

  // 4. Abandoned checkout lead capture + 3-step sequence + paid suppression
  const leadTime = new Date('2026-12-30T10:00:00Z');
  const cap1 = await mod.captureCheckoutLead('gat', { email: 'cart@buyer.com', firstName: 'Steve', option: 'trial' }, leadTime);
  assert.strictEqual(cap1.ok, true);
  // Before +1h: nothing sent
  const beforeLen = calls.length;
  await mod.sweep(new Date('2026-12-30T10:30:00Z'));
  assert.strictEqual(calls.length, beforeLen, 'Cart email 1 must wait 1 hour');
  // At +1h10m: gat-cart-1 sends
  await mod.sweep(new Date('2026-12-30T11:10:00Z'));
  assert.strictEqual(calls.length, beforeLen + 1);
  assert.strictEqual(calls[calls.length - 1].body.to[0], 'cart@buyer.com');
  assert.ok(calls[calls.length - 1].body.subject.includes('Did something get in the way'));

  // Buyer completes purchase before +24h -> must suppress gat-cart-2 and gat-cart-3!
  db.tables.gat_orders.push({ id: 'paid_cart', mode: 'live', option: 'trial', status: 'paid', email: 'cart@buyer.com', first_name: 'Steve', paid_at: new Date('2026-12-30T12:00:00Z'), created_at: new Date('2026-12-30T12:00:00Z') });
  const afterCart1 = calls.length;
  await mod.sweep(new Date('2026-12-31T12:00:00Z'));
  assert.strictEqual(calls.length, afterCart1, 'Paid buyer must be suppressed from cart step 2');
  assert.strictEqual(db.tables.carts.get(cap1.cartId).status, 'recovered');

  // 5. Unsubscribe token signature verification
  const unsubUrl = new URL(mod.internals.unsubscribeUrl('steve@buyer.com', 'cart', 'gat'));
  const verified = mod.internals.verifyUnsub(unsubUrl.searchParams.get('e'), unsubUrl.searchParams.get('scope'), unsubUrl.searchParams.get('brand'), unsubUrl.searchParams.get('k'));
  assert.strictEqual(verified, 'steve@buyer.com');
  assert.strictEqual(mod.internals.verifyUnsub(unsubUrl.searchParams.get('e'), 'cart', 'gat', '0'.repeat(32)), null);

  console.log('ALL FUNNEL EMAIL TESTS PASSED (5/5 suites, zero dashes, zero billing reminders, idempotency + backorder + suppression verified)');
}

runTests().catch(e => {
  console.error('TEST FAILED:', e);
  process.exit(1);
});
