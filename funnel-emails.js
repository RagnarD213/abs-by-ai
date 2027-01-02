'use strict';

// Great Again T (gat) + All American Greens (aag) retention and abandoned-checkout email engine.
//
// - Post-purchase value & stick-rate sequence: 7 emails per brand (Days 0, 3, 6, 10, 14, 20, 27).
//   Day 0 upgrades confirmationEmail() in gat-checkout.js / aag-checkout.js when enabled.
//   Days 3, 6, 10, 14, 20, 27 run via durable Postgres delivery records + Resend Idempotency-Key.
// - Abandoned-checkout recovery sequence: 3 emails per brand (+1h, +24h, +72h).
//   Captures leads from POST /api/:brand/checkout-lead (email blur) AND unpaid pending/expired rows
//   in gat_orders / aag_orders. Immediately suppresses if the email completes a paid order.
// - Zero billing reminders anywhere in this sequence (per Dan, 2026-12-27).
// - Safe activation barrier: funnel_email_meta.activated_at ensures historical orders from before
//   activation are never backfilled or emailed.
//
// Railway flags (all default false until enabled):
//   GAT_RETENTION_EMAILS_ENABLED=true|false
//   GAT_CART_RECOVERY_ENABLED=true|false
//   AAG_RETENTION_EMAILS_ENABLED=true|false
//   AAG_CART_RECOVERY_ENABLED=true|false
//   FUNNEL_EMAIL_DRY_RUN=true|false        (optional; defaults to false when enabled)
//   FUNNEL_EMAIL_ALLOWLIST=a@b.com,c@d.com (optional; if non-empty, only sends to listed addresses)
//   FUNNEL_EMAIL_START_AT=<ISO timestamp>  (optional override for activation watermark)

const crypto = require('crypto');
const fs = require('fs');
const path = require('path');

const DAY_MS = 86400000;
const HOUR_MS = 3600000;
const SUPPORT = 'support@sixpackabs.com';
const SHOP_URL = 'https://shop.sixpackabs.com';
const CATALOG_PATH = path.join(__dirname, 'Docs', 'funnel-emails', '2026-12-27-gat-aag-retention', 'emails-catalog.json');

const POST_DELAY_DAYS = {
  2: 3,
  3: 6,
  4: 10,
  5: 14,
  6: 20,
  7: 27,
};

const CART_DELAY_HOURS = [1, 24, 72];

const BRAND_CONFIG = {
  gat: {
    key: 'gat',
    name: 'Great Again T',
    accent: '#8a7440',
    dark: '#14201d',
    text: '#1f2a27',
    bgTint: '#f7f5ed',
    border: '#e3e5df',
    unitDetail: '60 tablets, 30-day supply',
    pages: {
      order: SHOP_URL + '/pages/great-again-t-order',
      account: SHOP_URL + '/pages/great-again-t-account',
      terms: SHOP_URL + '/pages/great-again-t-terms',
      returns: SHOP_URL + '/pages/great-again-t-shipping-and-returns',
    },
    tables: {
      orders: 'gat_orders',
      subs: 'gat_subscriptions',
    },
  },
  aag: {
    key: 'aag',
    name: 'All American Greens',
    accent: '#9a7d3a',
    dark: '#061E14',
    text: '#14201a',
    bgTint: '#f4f7f3',
    border: '#dce3dc',
    unitDetail: '30 servings, watermelon flavor',
    pages: {
      order: SHOP_URL + '/pages/greens-order',
      account: SHOP_URL + '/pages/greens-account',
      terms: SHOP_URL + '/pages/greens-terms',
      returns: SHOP_URL + '/pages/greens-shipping-and-returns',
    },
    tables: {
      orders: 'aag_orders',
      subs: 'aag_subscriptions',
    },
  },
};

const esc = s => String(s == null ? '' : s).replace(/[&<>"]/g, ch => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[ch]));
const clean = (v, max) => String(v == null ? '' : v).replace(/[\u0000-\u001f\u007f]/g, ' ').replace(/\s+/g, ' ').trim().slice(0, max);

function loadCatalog(catalogPath = CATALOG_PATH) {
  const raw = JSON.parse(fs.readFileSync(catalogPath, 'utf8'));
  const byId = new Map();
  for (const item of raw) byId.set(item.id, item);
  return { list: raw, byId };
}

function populate(str, tokens) {
  let out = String(str == null ? '' : str);
  for (const [k, v] of Object.entries(tokens)) {
    out = out.split('{{' + k + '}}').join(String(v == null ? '' : v));
  }
  return out;
}

function linkifyInline(escaped, tokens, brandCfg) {
  const labels = {
    account_url: 'your account page',
    checkout_url: 'your ' + brandCfg.name + ' order page',
    terms_url: 'Terms and Conditions',
    returns_url: 'Shipping and Returns',
  };
  let out = escaped.replace(/\{\{([a-z0-9_]+_url)\}\}/g, (_, tok) => {
    const href = esc(tokens[tok] || '');
    const label = labels[tok] || tok;
    return `<a href="${href}" style="color:#0d4a36;text-decoration:underline;font-weight:600">${label}</a>`;
  });
  out = out.replace(/(https:\/\/www\.youtube\.com\/watch\?v=[A-Za-z0-9_-]+)/g,
    '<a href="$1" style="color:#0d4a36;text-decoration:underline;font-weight:600">Watch on YouTube</a>');
  return populate(out, Object.fromEntries(Object.entries(tokens).map(([k, v]) => [k, esc(v)])));
}

function renderOrderSummaryHtml(brandCfg, orderNumber, kind, shippingToHtml) {
  const isSingle = kind === 'single';
  const prodPrice = isSingle ? '$97.00' : '$0.00';
  const shipPrice = isSingle ? '$0.00' : '$9.99';
  const totalPrice = isSingle ? '$97.00' : '$9.99';
  const shipRow = shippingToHtml
    ? `<div style="margin-top:10px;padding-top:10px;border-top:1px solid ${brandCfg.border};font-size:13px;color:#4a5550"><strong>Shipping to:</strong><br>${shippingToHtml}</div>`
    : '';
  return `<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="width:100%;border-collapse:collapse;margin:18px 0;background:${brandCfg.bgTint};border:1px solid ${brandCfg.border};border-radius:6px">
  <tr>
    <td style="padding:14px 16px;font-size:14px;line-height:1.5;color:${brandCfg.text}">
      <div style="font-size:12px;letter-spacing:.06em;text-transform:uppercase;font-weight:700;color:${brandCfg.accent};margin-bottom:8px">Order Summary (${esc(orderNumber)})</div>
      <table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="width:100%;border-collapse:collapse;font-size:14px">
        <tr>
          <td style="padding:5px 0;border-bottom:1px solid ${brandCfg.border}">${esc(brandCfg.name)} (${esc(brandCfg.unitDetail)})</td>
          <td style="padding:5px 0;border-bottom:1px solid ${brandCfg.border};text-align:right;font-weight:600">${prodPrice}</td>
        </tr>
        <tr>
          <td style="padding:5px 0;border-bottom:1px solid ${brandCfg.border}">Shipping and handling</td>
          <td style="padding:5px 0;border-bottom:1px solid ${brandCfg.border};text-align:right">${shipPrice}</td>
        </tr>
        <tr>
          <td style="padding:6px 0;font-weight:700">Total charged today</td>
          <td style="padding:6px 0;text-align:right;font-weight:700">${totalPrice}</td>
        </tr>
      </table>
      <div style="margin-top:10px;font-size:13px;color:#4a5550">Card statement name: <strong>SIXPACKABS.COM</strong></div>
      ${shipRow}
    </td>
  </tr>
</table>`;
}

function renderCtaHtml(label, urlToken, tokens, brandCfg) {
  if (!label || !urlToken) return '';
  const raw = String(urlToken).trim();
  const href = raw.startsWith('https://') ? raw : (tokens[raw.replace(/^\{\{|\}\}$/g, '').trim()] || '');
  if (!href) return '';
  const isVideo = href.includes('youtube.com');
  if (isVideo) {
    return `<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="width:100%;border-collapse:collapse;margin:20px 0;background:${brandCfg.bgTint};border:1px solid ${brandCfg.border};border-left:4px solid ${brandCfg.accent};border-radius:6px">
  <tr><td style="padding:14px 16px">
    <div style="font-size:11.5px;letter-spacing:.08em;text-transform:uppercase;font-weight:700;color:${brandCfg.accent};margin-bottom:6px">Complementary Video From Dan</div>
    <a href="${esc(href)}" style="display:inline-block;background:${brandCfg.dark};color:#ffffff;text-decoration:none;font-weight:700;font-size:15px;padding:12px 20px;border-radius:6px;margin-top:4px">&#9654;&nbsp; ${esc(label)}</a>
  </td></tr>
</table>`;
  }
  return `<p style="margin:22px 0"><a href="${esc(href)}" style="display:inline-block;background:${brandCfg.dark};color:#ffffff;text-decoration:none;font-weight:700;font-size:15px;padding:13px 22px;border-radius:6px">${esc(label)}</a></p>`;
}

function renderEmailMessage(item, brandKey, seqKey, tokens, opts = {}) {
  const brandCfg = BRAND_CONFIG[brandKey];
  const isDay0 = item.id.endsWith('-post-1');
  const isSingle = opts.kind === 'single';

  let subject = populate(item.subject, tokens);
  if (isDay0 && isSingle && tokens.order_number) {
    subject = `Your ${brandCfg.name} order ${tokens.order_number} is confirmed`;
  }
  const preview = populate(item.preview_text, tokens);

  const paragraphs = item.body_paragraphs.map(p => {
    let text = p;
    if (isDay0 && isSingle) {
      text = text
        .replace(/today's \$9\.99 shipping charge/gi, "today's $97.00 charge")
        .replace(/your first bottle of Great Again T/gi, 'your bottle of Great Again T')
        .replace(/your first tub of All American Greens/gi, 'your tub of All American Greens');
    }
    return text;
  });

  const parasHtml = [];
  paragraphs.forEach((p, idx) => {
    const htmlP = linkifyInline(esc(p), tokens, brandCfg).replace(/\n/g, '<br>');
    parasHtml.push(`<p style="margin:0 0 15px">${htmlP}</p>`);
    if (isDay0 && idx === 2) {
      parasHtml.push(renderOrderSummaryHtml(brandCfg, tokens.order_number || '', opts.kind || 'trial', opts.shippingToHtml || ''));
    }
  });

  const ctaHtml = renderCtaHtml(item.cta_label, item.cta_url_token, tokens, brandCfg);
  const signoffHtml = (item.signoff_lines || ['Dan Rose', 'Founder, SixPackAbs.com']).map(esc).join('<br>');
  const psHtml = item.ps_line
    ? `<p style="margin:16px 0 0;font-size:15px;color:${brandCfg.text}">${linkifyInline(esc(item.ps_line), tokens, brandCfg)}</p>`
    : '';

  let footerNote;
  if (seqKey === 'abandoned_cart') {
    footerNote = `You are receiving this email because you started an order on SixPackAbs.com. <a href="${esc(tokens.unsubscribe_url)}" style="color:#69706c;text-decoration:underline">Unsubscribe from checkout reminders</a>.`;
  } else if (isDay0) {
    footerNote = `This is an order confirmation for your SixPackAbs.com purchase. Check your order anytime on <a href="${esc(tokens.account_url)}" style="color:#69706c;text-decoration:underline">your account page</a> or view our <a href="${esc(tokens.terms_url)}" style="color:#69706c;text-decoration:underline">Terms</a> and <a href="${esc(tokens.returns_url)}" style="color:#69706c;text-decoration:underline">Shipping and Returns</a>.`;
  } else {
    footerNote = `You are receiving these complementary tips and videos because you ordered from SixPackAbs.com. <a href="${esc(tokens.unsubscribe_url)}" style="color:#69706c;text-decoration:underline">Stop tips and videos</a> (order notices will continue).`;
  }

  const html = `<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>${esc(subject)}</title>
</head>
<body style="margin:0;padding:0;background:#f2f3f0">
<div style="display:none;max-height:0;overflow:hidden;opacity:0;color:transparent">${esc(preview)}</div>
<table role="presentation" width="100%" cellpadding="0" cellspacing="0" style="width:100%;background:#f2f3f0;padding:24px 12px">
  <tr>
    <td align="center">
      <table role="presentation" width="580" cellpadding="0" cellspacing="0" style="width:100%;max-width:580px;background:#ffffff;border:1px solid ${brandCfg.border};border-radius:8px">
        <tr>
          <td style="padding:26px 28px 24px;font-family:Arial,Helvetica,sans-serif;font-size:16px;line-height:1.58;color:${brandCfg.text}">
            <p style="font-size:12px;letter-spacing:.1em;font-weight:700;color:${brandCfg.accent};margin:0 0 18px;text-transform:uppercase">SIXPACKABS.COM &middot; ${esc(brandCfg.name.toUpperCase())}</p>
            ${parasHtml.join('\n            ')}
            ${ctaHtml}
            <p style="margin:18px 0 0">${signoffHtml}</p>
            ${psHtml}
            <div style="margin-top:28px;padding-top:16px;border-top:1px solid ${brandCfg.border};font-size:12.5px;line-height:1.5;color:#69706c">
              <p style="margin:0 0 8px">Questions? Hit reply or write to <a href="mailto:${SUPPORT}" style="color:#69706c">${SUPPORT}</a>.</p>
              <p style="margin:0 0 8px">${footerNote}</p>
              <p style="margin:0">SixPackAbs.com is owned and operated by Rose Digital Holdings LLC, 3520 Cavu Rd, Georgetown, TX 78628.</p>
            </div>
          </td>
        </tr>
      </table>
    </td>
  </tr>
</table>
</body>
</html>`;

  const textLines = [];
  paragraphs.forEach((p, idx) => {
    textLines.push(populate(p, tokens));
    textLines.push('');
    if (isDay0 && idx === 2) {
      const prodPrice = isSingle ? '$97.00' : '$0.00';
      const shipPrice = isSingle ? '$0.00' : '$9.99';
      const totalPrice = isSingle ? '$97.00' : '$9.99';
      textLines.push(`ORDER SUMMARY (${tokens.order_number || ''})`);
      textLines.push(`- ${brandCfg.name} (${brandCfg.unitDetail}): ${prodPrice}`);
      textLines.push(`- Shipping and handling: ${shipPrice}`);
      textLines.push(`- Total charged today: ${totalPrice}`);
      textLines.push('- Card statement name: SIXPACKABS.COM');
      textLines.push('');
    }
  });
  if (item.cta_label && item.cta_url_token) {
    const raw = String(item.cta_url_token).trim();
    const target = raw.startsWith('https://') ? raw : populate(raw, tokens);
    if (target) {
      textLines.push(`${item.cta_label}: ${target}`);
      textLines.push('');
    }
  }
  textLines.push(...(item.signoff_lines || ['Dan Rose', 'Founder, SixPackAbs.com']));
  if (item.ps_line) {
    textLines.push('');
    textLines.push(populate(item.ps_line, tokens));
  }
  textLines.push('', '---', `Questions? Reply to this email or write to ${SUPPORT}.`);
  if (seqKey === 'abandoned_cart') {
    textLines.push(`Unsubscribe from checkout reminders: ${tokens.unsubscribe_url}`);
  } else if (isDay0) {
    textLines.push(`Check your order: ${tokens.account_url}`);
    textLines.push(`Terms: ${tokens.terms_url} | Shipping and Returns: ${tokens.returns_url}`);
  } else {
    textLines.push(`Stop tips and videos (order notices continue): ${tokens.unsubscribe_url}`);
  }
  textLines.push('SixPackAbs.com is owned and operated by Rose Digital Holdings LLC, 3520 Cavu Rd, Georgetown, TX 78628.');

  return { subject, html, text: textLines.join('\n') };
}

function createFunnelEmails({ db, dbReady, express, rateLimit, env = process.env, fetchImpl = fetch, log = console, now = () => new Date(), catalogPath = CATALOG_PATH }) {
  const catalog = loadCatalog(catalogPath);
  const SITE_URL = (env.SITE_URL || 'https://absbyai.com').replace(/\/+$/, '');
  const DRY_RUN = env.FUNNEL_EMAIL_DRY_RUN === 'true';
  const ALLOWLIST = new Set(String(env.FUNNEL_EMAIL_ALLOWLIST || '').split(',').map(s => s.trim().toLowerCase()).filter(Boolean));
  const ORIGINS = new Set(
    String(env.GAT_ALLOWED_ORIGINS || env.AAG_ALLOWED_ORIGINS || SHOP_URL)
      .split(',').map(s => s.trim()).filter(Boolean)
  );
  ORIGINS.add(SHOP_URL);

  const brandMode = b => {
    const sk = b === 'gat' ? (env.GAT_STRIPE_SECRET_KEY || '') : (env.AAG_STRIPE_SECRET_KEY || '');
    return sk.startsWith('sk_live_') ? 'live' : sk.startsWith('sk_test_') ? 'test' : 'off';
  };
  const aagPaused = () => env.AAG_SALES_PAUSED === '1' || env.AAG_SALES_PAUSED === 'true';
  const brandFlags = b => ({
    retention: (b === 'gat' ? env.GAT_RETENTION_EMAILS_ENABLED : env.AAG_RETENTION_EMAILS_ENABLED) === 'true',
    cart: (b === 'gat' ? env.GAT_CART_RECOVERY_ENABLED : env.AAG_CART_RECOVERY_ENABLED) === 'true' && !(b === 'aag' && aagPaused()),
  });
  const brandResendKey = b => b === 'gat'
    ? (env.GAT_RESEND_API_KEY || env.RESEND_API_KEY || '')
    : (env.AAG_RESEND_API_KEY || env.GAT_RESEND_API_KEY || env.RESEND_API_KEY || '');
  const brandFrom = b => b === 'gat'
    ? (env.GAT_FUNNEL_FROM || 'Dan Rose | SixPackAbs.com <orders@sixpackabs.com>')
    : (env.AAG_FUNNEL_FROM || env.GAT_FUNNEL_FROM || 'Dan Rose | SixPackAbs.com <orders@sixpackabs.com>');
  const brandSecret = b => {
    const s = b === 'gat'
      ? (env.GAT_LINK_SECRET || env.GAT_STRIPE_WEBHOOK_SECRET || env.UNSUB_SECRET || '')
      : (env.AAG_LINK_SECRET || env.AAG_STRIPE_WEBHOOK_SECRET || env.GAT_LINK_SECRET || env.UNSUB_SECRET || '');
    return s;
  };
  const accountLinkFor = (b, orderId) => {
    const secret = brandSecret(b);
    const prefix = b === 'gat' ? 'acct:' : 'aag-acct:';
    const sig = secret ? crypto.createHmac('sha256', secret).update(prefix + orderId).digest('hex').slice(0, 32) : '';
    return `${BRAND_CONFIG[b].pages.account}?o=${encodeURIComponent(orderId)}&k=${sig}`;
  };
  const unsubSign = (emailLower, scope, brand) => {
    const secret = brandSecret(brand) || 'fallback-unsub-key';
    return crypto.createHmac('sha256', secret).update(`funnel-unsub:${brand}:${scope}:${emailLower}`).digest('hex').slice(0, 32);
  };
  const unsubscribeUrl = (email, scope, brand) => {
    const e = String(email || '').trim().toLowerCase();
    const b64 = Buffer.from(e, 'utf8').toString('base64url');
    const k = unsubSign(e, scope, brand);
    return `${SITE_URL}/api/funnel-emails/unsubscribe?e=${encodeURIComponent(b64)}&scope=${encodeURIComponent(scope)}&brand=${encodeURIComponent(brand)}&k=${k}`;
  };
  const verifyUnsub = (b64, scope, brand, k) => {
    if (!['cart', 'tips'].includes(scope) || !['gat', 'aag'].includes(brand)) return null;
    if (typeof k !== 'string' || k.length !== 32) return null;
    let emailLower;
    try { emailLower = Buffer.from(String(b64 || ''), 'base64url').toString('utf8').trim().toLowerCase(); }
    catch { return null; }
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(emailLower)) return null;
    const expected = Buffer.from(unsubSign(emailLower, scope, brand));
    const actual = Buffer.from(k);
    if (actual.length !== expected.length || !crypto.timingSafeEqual(actual, expected)) return null;
    return emailLower;
  };

  let tablesReady = null;
  function ready() {
    if (!db) return Promise.reject(new Error('Database unavailable'));
    if (!tablesReady) {
      tablesReady = Promise.resolve(dbReady).then(() => db.query(`
        CREATE TABLE IF NOT EXISTS funnel_email_meta (
          brand TEXT PRIMARY KEY,
          activated_at TIMESTAMPTZ NOT NULL DEFAULT now()
        );
        CREATE TABLE IF NOT EXISTS funnel_abandoned_carts (
          id TEXT PRIMARY KEY,
          brand TEXT NOT NULL CHECK (brand IN ('gat', 'aag')),
          mode TEXT NOT NULL CHECK (mode IN ('test', 'live')),
          email TEXT NOT NULL,
          first_name TEXT,
          option TEXT NOT NULL DEFAULT 'trial',
          resume_url TEXT NOT NULL,
          status TEXT NOT NULL DEFAULT 'open' CHECK (status IN ('open', 'recovered', 'completed', 'unsubscribed', 'expired')),
          step INTEGER NOT NULL DEFAULT 0,
          next_at TIMESTAMPTZ NOT NULL,
          created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
          updated_at TIMESTAMPTZ NOT NULL DEFAULT now()
        );
        CREATE INDEX IF NOT EXISTS funnel_abandoned_carts_due
          ON funnel_abandoned_carts (brand, mode, status, next_at);
        CREATE INDEX IF NOT EXISTS funnel_abandoned_carts_email
          ON funnel_abandoned_carts (brand, lower(email), created_at DESC);
        CREATE TABLE IF NOT EXISTS funnel_email_deliveries (
          send_key TEXT PRIMARY KEY,
          brand TEXT NOT NULL CHECK (brand IN ('gat', 'aag')),
          sequence TEXT NOT NULL CHECK (sequence IN ('post_purchase', 'abandoned_cart')),
          step_id TEXT NOT NULL,
          recipient_email TEXT NOT NULL,
          ref_id TEXT NOT NULL,
          payload JSONB NOT NULL,
          lease_until TIMESTAMPTZ,
          first_attempt_at TIMESTAMPTZ,
          sent_at TIMESTAMPTZ,
          provider_id TEXT,
          blocked BOOLEAN NOT NULL DEFAULT false,
          last_error TEXT,
          created_at TIMESTAMPTZ NOT NULL DEFAULT now()
        );
        CREATE INDEX IF NOT EXISTS funnel_email_deliveries_ref
          ON funnel_email_deliveries (brand, ref_id);
        CREATE TABLE IF NOT EXISTS funnel_email_suppressions (
          email_lower TEXT NOT NULL,
          scope TEXT NOT NULL,
          brand TEXT NOT NULL DEFAULT 'all',
          reason TEXT NOT NULL,
          created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
          PRIMARY KEY (email_lower, scope, brand)
        );
      `)).catch(e => { tablesReady = null; throw e; });
    }
    return tablesReady;
  }

  async function getActivatedAt(brand, time) {
    if (env.FUNNEL_EMAIL_START_AT) {
      const parsed = new Date(env.FUNNEL_EMAIL_START_AT);
      if (!Number.isNaN(parsed.getTime())) return parsed;
    }
    await db.query(`INSERT INTO funnel_email_meta (brand, activated_at) VALUES ($1, $2) ON CONFLICT (brand) DO NOTHING`, [brand, time]);
    const res = await db.query('SELECT activated_at FROM funnel_email_meta WHERE brand = $1', [brand]);
    return new Date(res.rows[0].activated_at);
  }

  async function isSuppressed(email, scope, brand) {
    const emailLower = String(email || '').trim().toLowerCase();
    if (!emailLower || /@example\.(com|net|org)$/i.test(emailLower)) return true;
    const res = await db.query(
      `SELECT 1 FROM funnel_email_suppressions
       WHERE email_lower = $1 AND (scope = $2 OR scope = 'all') AND (brand = $3 OR brand = 'all') LIMIT 1`,
      [emailLower, scope, brand]
    );
    return res.rowCount > 0;
  }

  function shippingEtaNote(brand) {
    if (brand === 'aag') {
      const delay = clean(env.AAG_BACKORDER_DELAY || '', 80);
      if (delay) {
        return `is reserved and currently on a temporary ${delay} shipping delay due to high demand, and it will ship out automatically as soon as our next batch arrives`;
      }
      return 'ships within 2 to 5 business days and typically arrives in 5 to 10 business days';
    }
    return 'ships within 2 to 5 business days';
  }

  function day0Email(brand, order, kind, orderName, extra = {}) {
    if (!brandFlags(brand).retention) return null;
    const item = catalog.byId.get(`${brand}-post-1`);
    if (!item) return null;
    const cfg = BRAND_CONFIG[brand];
    const tokens = {
      first_name: clean(order.first_name || 'there', 60) || 'there',
      order_number: clean(orderName || order.id || '', 40),
      account_url: extra.accountUrl || accountLinkFor(brand, order.id),
      terms_url: cfg.pages.terms,
      returns_url: cfg.pages.returns,
      shipping_eta_note: extra.backorderDelay
        ? `is reserved and currently on a temporary ${clean(extra.backorderDelay, 80)} shipping delay due to high demand, and it will ship out automatically as soon as our next batch arrives`
        : shippingEtaNote(brand),
    };
    return renderEmailMessage(item, brand, 'post_purchase', tokens, { kind, shippingToHtml: extra.shippingToHtml || '' });
  }

  async function deliverDurable({ sendKey, brand, sequence, stepId, to, refId, payload, time }) {
    const mode = brandMode(brand);
    const emailLower = String(to || '').trim().toLowerCase();
    if (ALLOWLIST.size > 0 && !ALLOWLIST.has(emailLower)) return { skipped: 'allowlist' };
    if (mode === 'test' && !/^delivered(?:[+][a-z0-9._-]+)?@resend[.]dev$/i.test(emailLower)) {
      return { skipped: 'test_mode_suppressed' };
    }
    if (DRY_RUN) {
      log.log('FUNNEL_EMAIL_DRY_RUN', sendKey, emailLower, payload.subject);
      return { skipped: 'dry_run' };
    }
    const apiKey = brandResendKey(brand);
    if (!apiKey) {
      log.warn('FUNNEL_EMAIL_SKIPPED_NO_KEY', sendKey);
      return { skipped: 'no_key' };
    }

    await db.query(
      `INSERT INTO funnel_email_deliveries (send_key, brand, sequence, step_id, recipient_email, ref_id, payload)
       VALUES ($1,$2,$3,$4,$5,$6,$7) ON CONFLICT (send_key) DO NOTHING`,
      [sendKey, brand, sequence, stepId, emailLower, refId, JSON.stringify(payload)]
    );
    const claim = await db.query(
      `UPDATE funnel_email_deliveries SET lease_until = $2, first_attempt_at = COALESCE(first_attempt_at, $3)
       WHERE send_key = $1 AND sent_at IS NULL AND blocked = false
       AND (lease_until IS NULL OR lease_until < $3) RETURNING *`,
      [sendKey, new Date(time.getTime() + 5 * 60000), time]
    );
    const row = claim.rows[0];
    if (!row) return { skipped: 'already_claimed_or_sent' };

    if (time.getTime() - new Date(row.first_attempt_at).getTime() > 23 * HOUR_MS) {
      await db.query(
        `UPDATE funnel_email_deliveries SET blocked = true, last_error = $2 WHERE send_key = $1`,
        [sendKey, 'Delivery uncertain beyond 24h idempotency window; inspect Resend log']
      );
      log.error('FUNNEL_EMAIL_REVIEW_REQUIRED', sendKey);
      return { blocked: true };
    }

    try {
      const response = await fetchImpl('https://api.resend.com/emails', {
        method: 'POST',
        headers: {
          Authorization: 'Bearer ' + apiKey,
          'Content-Type': 'application/json',
          'Idempotency-Key': sendKey,
        },
        body: JSON.stringify(row.payload),
      });
      if (!response.ok) throw new Error(`Resend ${response.status}: ${(await response.text()).slice(0, 200)}`);
      const result = await response.json();
      if (!result.id) throw new Error('Resend response has no email id');
      await db.query(
        `UPDATE funnel_email_deliveries SET sent_at = $2, provider_id = $3, last_error = NULL WHERE send_key = $1`,
        [sendKey, time, result.id]
      );
      log.log('FUNNEL_EMAIL_SENT', sendKey, result.id);
      return { sent: true, id: result.id };
    } catch (err) {
      await db.query(
        `UPDATE funnel_email_deliveries SET last_error = $2 WHERE send_key = $1`,
        [sendKey, String(err.message).slice(0, 300)]
      );
      log.error('FUNNEL_EMAIL_FAILED', sendKey, err.message);
      return { error: err.message };
    }
  }

  async function captureCheckoutLead(brand, body, time = now()) {
    if (!BRAND_CONFIG[brand]) throw new Error('Unknown brand');
    const mode = brandMode(brand);
    if (mode === 'off' || !brandFlags(brand).cart) return { ok: true, gated: true };
    await ready();

    const email = clean(body && body.email, 160).toLowerCase();
    const firstName = clean(body && body.firstName, 60);
    const option = body && body.option === 'single' ? 'single' : 'trial';
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(email)) return { ok: false, ignored: 'invalid_email' };
    if (await isSuppressed(email, 'cart', brand)) return { ok: true, suppressed: true };

    const cfg = BRAND_CONFIG[brand];
    const paid = await db.query(
      `SELECT 1 FROM ${cfg.tables.orders} WHERE mode = $1 AND lower(email) = $2 AND status = 'paid' AND paid_at >= $3 LIMIT 1`,
      [mode, email, new Date(time.getTime() - 30 * DAY_MS)]
    );
    if (paid.rowCount > 0) return { ok: true, alreadyPaid: true };

    const recent = await db.query(
      `SELECT id, status FROM funnel_abandoned_carts WHERE brand = $1 AND mode = $2 AND lower(email) = $3
       AND created_at >= $4 ORDER BY created_at DESC LIMIT 1`,
      [brand, mode, email, new Date(time.getTime() - 14 * DAY_MS)]
    );
    const resumeUrl = option === 'single' ? `${cfg.pages.order}?option=single` : cfg.pages.order;
    if (recent.rowCount > 0) {
      if (recent.rows[0].status === 'open') {
        await db.query(
          `UPDATE funnel_abandoned_carts SET first_name = COALESCE(NULLIF($2, ''), first_name), option = $3, resume_url = $4, updated_at = $5 WHERE id = $1`,
          [recent.rows[0].id, firstName, option, resumeUrl, time]
        );
      }
      return { ok: true, deduped: true, cartId: recent.rows[0].id };
    }

    const id = crypto.randomBytes(12).toString('hex');
    const nextAt = new Date(time.getTime() + CART_DELAY_HOURS[0] * HOUR_MS);
    await db.query(
      `INSERT INTO funnel_abandoned_carts (id, brand, mode, email, first_name, option, resume_url, status, step, next_at, created_at, updated_at)
       VALUES ($1,$2,$3,$4,$5,$6,$7,'open',0,$8,$9,$9)`,
      [id, brand, mode, email, firstName || null, option, resumeUrl, nextAt, time]
    );
    return { ok: true, cartId: id };
  }

  async function enrollPendingOrdersAsCarts(brand, mode, activatedAt, time) {
    const cfg = BRAND_CONFIG[brand];
    const cutoff = new Date(time.getTime() - 60 * 60000);
    const pending = await db.query(
      `SELECT o.id, o.email, o.first_name, o.option, o.created_at
       FROM ${cfg.tables.orders} o
       WHERE o.mode = $1 AND o.status IN ('pending', 'expired')
         AND o.created_at >= $2 AND o.created_at <= $3
         AND NOT EXISTS (
           SELECT 1 FROM ${cfg.tables.orders} p
           WHERE p.mode = $1 AND lower(p.email) = lower(o.email) AND p.status = 'paid' AND p.paid_at >= o.created_at - interval '1 hour'
         )
         AND NOT EXISTS (
           SELECT 1 FROM funnel_abandoned_carts c
           WHERE c.brand = $4 AND c.mode = $1 AND lower(c.email) = lower(o.email) AND c.created_at >= $5
         )
       ORDER BY o.created_at ASC LIMIT 50`,
      [mode, activatedAt, cutoff, brand, new Date(time.getTime() - 14 * DAY_MS)]
    );
    for (const row of pending.rows) {
      const email = clean(row.email, 160).toLowerCase();
      if (!email || await isSuppressed(email, 'cart', brand)) continue;
      const id = 'ord_' + row.id;
      const resumeUrl = row.option === 'single' ? `${cfg.pages.order}?option=single` : cfg.pages.order;
      await db.query(
        `INSERT INTO funnel_abandoned_carts (id, brand, mode, email, first_name, option, resume_url, status, step, next_at, created_at, updated_at)
         VALUES ($1,$2,$3,$4,$5,$6,$7,'open',0,$8,$9,$10) ON CONFLICT (id) DO NOTHING`,
        [id, brand, mode, email, clean(row.first_name, 60) || null, row.option || 'trial', resumeUrl,
          new Date(new Date(row.created_at).getTime() + CART_DELAY_HOURS[0] * HOUR_MS), row.created_at, time]
      );
    }
  }

  async function sweepPostPurchase(brand, time) {
    const mode = brandMode(brand);
    if (mode === 'off' || !brandFlags(brand).retention) return { sent: 0, skipped: true };
    const cfg = BRAND_CONFIG[brand];
    const activatedAt = await getActivatedAt(brand, time);
    // For AAG backorder mode (trialDays > 30), shift Days 3..27 so usage emails start when the tub actually lands.
    const trialDays = brand === 'aag' ? Math.max(30, Number(env.AAG_TRIAL_DAYS) || 30) : 30;
    const backorderShiftDays = brand === 'aag' ? Math.max(0, trialDays - 30) : 0;

    // Fetch active paid orders from after activation (within the last 90 days + backorder shift).
    const windowDays = 45 + backorderShiftDays;
    const replacedClause = brand === 'aag' ? 's.replaced_at IS NOT NULL' : 'false';
    const { rows } = await db.query(
      `SELECT o.id, o.email, o.first_name, o.option, o.paid_at,
              s.canceled_at, ${replacedClause} AS sub_replaced
       FROM ${cfg.tables.orders} o
       LEFT JOIN ${cfg.tables.subs} s ON s.order_id = o.id
       WHERE o.mode = $1 AND o.status = 'paid' AND o.paid_at IS NOT NULL
         AND o.paid_at >= $2 AND o.paid_at >= $3
       ORDER BY o.paid_at ASC LIMIT 200`,
      [mode, activatedAt, new Date(time.getTime() - windowDays * DAY_MS)]
    );

    let sent = 0;
    for (const order of rows) {
      // If a trial buyer cancelled (and was NOT replaced by an Upsell 1 prepaid pack), stop coaching tips.
      if (order.canceled_at && !order.sub_replaced) continue;
      if (await isSuppressed(order.email, 'tips', brand)) continue;

      const paidMs = new Date(order.paid_at).getTime();
      const elapsedDays = (time.getTime() - paidMs) / DAY_MS;

      for (const stepNum of [2, 3, 4, 5, 6, 7]) {
        const targetDay = POST_DELAY_DAYS[stepNum] + backorderShiftDays;
        // Send if past targetDay, and within a 10-day catch-up window (never send stale week-1 tips a month late).
        if (elapsedDays < targetDay || elapsedDays > targetDay + 10) continue;

        const stepId = `${brand}-post-${stepNum}`;
        const sendKey = `${brand}/post/step${stepNum}/${order.id}`;
        const existing = await db.query('SELECT sent_at, blocked FROM funnel_email_deliveries WHERE send_key = $1', [sendKey]);
        if (existing.rowCount > 0 && (existing.rows[0].sent_at || existing.rows[0].blocked)) continue;

        const item = catalog.byId.get(stepId);
        if (!item) continue;
        const unsub = unsubscribeUrl(order.email, 'tips', brand);
        const tokens = {
          first_name: clean(order.first_name || 'there', 60) || 'there',
          order_number: order.id,
          account_url: accountLinkFor(brand, order.id),
          terms_url: cfg.pages.terms,
          returns_url: cfg.pages.returns,
          unsubscribe_url: unsub,
          shipping_eta_note: shippingEtaNote(brand),
        };
        const rendered = renderEmailMessage(item, brand, 'post_purchase', tokens, { kind: order.option });
        const payload = {
          from: brandFrom(brand),
          to: [clean(order.email, 160).toLowerCase()],
          reply_to: SUPPORT,
          subject: (mode === 'test' ? '[TEST] ' : '') + rendered.subject,
          html: rendered.html,
          text: rendered.text,
          headers: {
            'List-Unsubscribe': `<${unsub}>`,
            'List-Unsubscribe-Post': 'List-Unsubscribe=One-Click',
          },
          tags: [
            { name: 'brand', value: brand },
            { name: 'sequence', value: 'post_purchase' },
            { name: 'step', value: stepId },
          ],
        };
        const res = await deliverDurable({
          sendKey, brand, sequence: 'post_purchase', stepId, to: order.email, refId: order.id, payload, time,
        });
        if (res.sent) sent++;
        // Send at most one post-purchase email per order per sweep so nothing ever bunches up.
        break;
      }
    }
    return { sent };
  }

  async function sweepAbandonedCarts(brand, time) {
    const mode = brandMode(brand);
    if (mode === 'off' || !brandFlags(brand).cart) return { sent: 0, skipped: true };
    const cfg = BRAND_CONFIG[brand];
    const activatedAt = await getActivatedAt(brand, time);

    await enrollPendingOrdersAsCarts(brand, mode, activatedAt, time);

    const { rows } = await db.query(
      `SELECT * FROM funnel_abandoned_carts
       WHERE brand = $1 AND mode = $2 AND status = 'open' AND next_at <= $3
       ORDER BY next_at ASC LIMIT 100`,
      [brand, mode, time]
    );

    let sent = 0;
    for (const cart of rows) {
      // Hard suppression: if this email has paid since 1h before cart creation, mark recovered and stop.
      const paid = await db.query(
        `SELECT 1 FROM ${cfg.tables.orders}
         WHERE mode = $1 AND lower(email) = $2 AND status = 'paid' AND paid_at >= $3 LIMIT 1`,
        [mode, cart.email.toLowerCase(), new Date(new Date(cart.created_at).getTime() - HOUR_MS)]
      );
      if (paid.rowCount > 0) {
        await db.query(`UPDATE funnel_abandoned_carts SET status = 'recovered', updated_at = $2 WHERE id = $1`, [cart.id, time]);
        continue;
      }
      if (await isSuppressed(cart.email, 'cart', brand)) {
        await db.query(`UPDATE funnel_abandoned_carts SET status = 'unsubscribed', updated_at = $2 WHERE id = $1`, [cart.id, time]);
        continue;
      }
      // Expire stale carts older than 7 days that never finished.
      if (time.getTime() - new Date(cart.created_at).getTime() > 7 * DAY_MS) {
        await db.query(`UPDATE funnel_abandoned_carts SET status = 'expired', updated_at = $2 WHERE id = $1`, [cart.id, time]);
        continue;
      }

      const stepNum = cart.step + 1; // 1, 2, 3
      if (stepNum > 3) {
        await db.query(`UPDATE funnel_abandoned_carts SET status = 'completed', updated_at = $2 WHERE id = $1`, [cart.id, time]);
        continue;
      }

      const stepId = `${brand}-cart-${stepNum}`;
      const sendKey = `${brand}/cart/step${stepNum}/${cart.id}`;
      const item = catalog.byId.get(stepId);
      if (!item) continue;

      const unsub = unsubscribeUrl(cart.email, 'cart', brand);
      const tokens = {
        first_name_or_there: clean(cart.first_name || '', 60) || 'there',
        checkout_url: cart.resume_url || cfg.pages.order,
        terms_url: cfg.pages.terms,
        returns_url: cfg.pages.returns,
        unsubscribe_url: unsub,
      };
      const rendered = renderEmailMessage(item, brand, 'abandoned_cart', tokens);
      const payload = {
        from: brandFrom(brand),
        to: [cart.email.toLowerCase()],
        reply_to: SUPPORT,
        subject: (mode === 'test' ? '[TEST] ' : '') + rendered.subject,
        html: rendered.html,
        text: rendered.text,
        headers: {
          'List-Unsubscribe': `<${unsub}>`,
          'List-Unsubscribe-Post': 'List-Unsubscribe=One-Click',
        },
        tags: [
          { name: 'brand', value: brand },
          { name: 'sequence', value: 'abandoned_cart' },
          { name: 'step', value: stepId },
        ],
      };

      const res = await deliverDurable({
        sendKey, brand, sequence: 'abandoned_cart', stepId, to: cart.email, refId: cart.id, payload, time,
      });

      // Advance cart step only when sent (or already sent earlier before a crash).
      const checkSent = await db.query('SELECT sent_at FROM funnel_email_deliveries WHERE send_key = $1 AND sent_at IS NOT NULL', [sendKey]);
      if (res.sent || checkSent.rowCount > 0) {
        if (res.sent) sent++;
        const nextStep = cart.step + 1;
        if (nextStep >= 3) {
          await db.query(`UPDATE funnel_abandoned_carts SET step = 3, status = 'completed', updated_at = $2 WHERE id = $1`, [cart.id, time]);
        } else {
          const nextAt = new Date(new Date(cart.created_at).getTime() + CART_DELAY_HOURS[nextStep] * HOUR_MS);
          await db.query(`UPDATE funnel_abandoned_carts SET step = $2, next_at = $3, updated_at = $4 WHERE id = $1`,
            [cart.id, nextStep, nextAt, time]);
        }
      }
    }
    return { sent };
  }

  async function sweep(time = now()) {
    if (!db) return { skipped: true };
    const anyOn = brandFlags('gat').retention || brandFlags('gat').cart || brandFlags('aag').retention || brandFlags('aag').cart;
    if (!anyOn) return { skipped: true, reason: 'all_flags_off' };
    await ready();
    const out = {};
    for (const brand of ['gat', 'aag']) {
      out[brand] = {
        post: await sweepPostPurchase(brand, time),
        cart: await sweepAbandonedCarts(brand, time),
      };
    }
    return out;
  }

  function router() {
    const r = express.Router();
    const json = express.json({ limit: '10kb' });
    const clientIp = req => {
      const xff = String(req.headers['x-forwarded-for'] || '').split(',')[0].trim();
      return xff || req.socket?.remoteAddress || req.ip || 'unknown';
    };
    const limiter = rateLimit
      ? rateLimit({
          windowMs: 10 * 60000, max: 15, standardHeaders: true, legacyHeaders: false,
          keyGenerator: clientIp, validate: false,
          message: { error: 'Too many requests.' },
        })
      : (req, res, next) => next();

    const originCheck = (req, res, next) => {
      const o = req.headers.origin;
      if (o && !ORIGINS.has(o)) return res.status(403).json({ error: 'Not allowed.' });
      next();
    };

    const leadHandler = brand => async (req, res) => {
      res.set('Cache-Control', 'no-store');
      try {
        const result = await captureCheckoutLead(brand, req.body || {});
        res.json(result);
      } catch (e) {
        log.error(`FUNNEL_LEAD_${brand.toUpperCase()}_ERROR:`, e.message);
        res.status(500).json({ error: 'Could not save checkout progress.' });
      }
    };

    r.post('/api/gat/checkout-lead', originCheck, limiter, json, leadHandler('gat'));
    r.post('/api/aag/checkout-lead', originCheck, limiter, json, leadHandler('aag'));

    r.all('/api/funnel-emails/unsubscribe', async (req, res) => {
      try {
        await ready();
        const emailLower = verifyUnsub(req.query.e, req.query.scope, req.query.brand, req.query.k);
        if (!emailLower) return res.status(400).send('<p>This unsubscribe link is not valid.</p>');
        const scope = req.query.scope;
        const brand = req.query.brand;
        await db.query(
          `INSERT INTO funnel_email_suppressions (email_lower, scope, brand, reason)
           VALUES ($1, $2, $3, $4) ON CONFLICT (email_lower, scope, brand) DO NOTHING`,
          [emailLower, scope, brand, 'unsubscribe_' + scope]
        );
        if (scope === 'cart') {
          await db.query(
            `UPDATE funnel_abandoned_carts SET status = 'unsubscribed', updated_at = now()
             WHERE brand = $1 AND lower(email) = $2 AND status = 'open'`,
            [brand, emailLower]
          );
        }
        const label = scope === 'cart' ? 'checkout reminder emails' : 'tips and video emails';
        res.type('html').send(
          `<div style="font-family:Arial,sans-serif;max-width:520px;margin:40px auto;line-height:1.55;color:#1f2a27">
            <h2 style="margin-bottom:10px">You are unsubscribed</h2>
            <p>You have stopped ${esc(BRAND_CONFIG[brand].name)} ${label}. Order confirmations and support replies will still go through if you need help.</p>
            <p>Questions? Write to <a href="mailto:${SUPPORT}">${SUPPORT}</a>.</p>
          </div>`
        );
      } catch (e) {
        log.error('FUNNEL_UNSUB_ERROR:', e.message);
        res.status(503).send('<p>Please try again shortly.</p>');
      }
    });

    r.get('/api/funnel-emails/status', (req, res) => {
      res.set('Cache-Control', 'no-store');
      res.json({
        ok: true,
        templatesLoaded: catalog.list.length,
        dryRun: DRY_RUN,
        allowlistCount: ALLOWLIST.size,
        gat: { mode: brandMode('gat'), ...brandFlags('gat'), legacyBillingReminder: env.GAT_LEGACY_BILLING_REMINDER_ENABLED !== 'false' },
        aag: { mode: brandMode('aag'), ...brandFlags('aag'), paused: aagPaused(), legacyBillingReminder: env.AAG_LEGACY_BILLING_REMINDER_ENABLED !== 'false', trialDays: Math.max(30, Number(env.AAG_TRIAL_DAYS) || 30), backorderDelay: aagPaused() ? null : (clean(env.AAG_BACKORDER_DELAY || '', 80) || null) },
      });
    });

    return r;
  }

  return {
    router,
    sweep,
    day0Email,
    captureCheckoutLead,
    isEnabled: (brand, seq) => brandFlags(brand)[seq] === true,
    internals: { catalog, renderEmailMessage, unsubscribeUrl, verifyUnsub, ready },
  };
}

module.exports = { createFunnelEmails, loadCatalog, BRAND_CONFIG };
