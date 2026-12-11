// node scripts/gat/test-rate-limits.js
// Run the real Express routers in memory. No listening port, external database or payment calls.
'use strict';
const assert = require('node:assert/strict');
const { test } = require('node:test');
const { IncomingMessage, ServerResponse } = require('node:http');
const { Socket } = require('node:net');
const express = require('express');
const rateLimit = require('express-rate-limit');
const { newDb } = require('pg-mem');
const { createGatCheckout } = require('../../gat-checkout');
const { createAagCheckout } = require('../../aag-checkout');

const proxy = '10.0.0.1';
const alice = '203.0.113.10';
const bob = '198.51.100.20';

function request(app, method, url, forwarded, body) {
  const socket = new Socket();
  Object.defineProperty(socket, 'remoteAddress', { value: proxy });
  const req = new IncomingMessage(socket);
  req.method = method;
  req.url = url;
  if (forwarded) req.headers['x-forwarded-for'] = forwarded;
  if (body) {
    const data = Buffer.from(JSON.stringify(body));
    req.headers['content-type'] = 'application/json';
    req.headers['content-length'] = String(data.length);
    req.push(data);
  }
  req.push(null);
  const res = new ServerResponse(req);
  return new Promise((resolve, reject) => {
    res.end = () => resolve(res);
    app(req, res, err => reject(err || new Error('Unmatched route: ' + url)));
  });
}

// A trial order exercises the actual INSERT, including the address recorded for disputes.
function fakeStripe() {
  return {
    prices: { list: async ({ lookup_keys: [id] }) => ({ data: [{ id, unit_amount: Number(id.split('_').pop()) }] }) },
    customers: { create: async () => ({ id: 'cus_test' }) },
    subscriptions: { create: async () => ({ id: 'sub_test', latest_invoice: {
      id: 'in_test', amount_due: 999, payment_intent: { id: 'pi_test', amount: 999 },
    } }) },
  };
}

test('checkout limits and order IPs behind a single proxy', async t => {
  const stderr = t.mock.method(process.stderr, 'write');
  const app = express();
  app.disable('trust proxy');
  const { Pool } = newDb().adapters.createPg();
  const db = new Pool();
  t.after(() => db.end());
  const env = {
    GAT_STRIPE_SECRET_KEY: 'sk_test_fake', GAT_STRIPE_PUBLISHABLE_KEY: 'pk_test_fake', GAT_LINK_SECRET: 'fake',
    AAG_STRIPE_SECRET_KEY: 'sk_test_fake', AAG_STRIPE_PUBLISHABLE_KEY: 'pk_test_fake', AAG_LINK_SECRET: 'fake',
  };
  for (const create of [createGatCheckout, createAagCheckout]) {
    app.use(create({ db, env, express, rateLimit, stripeFactory: fakeStripe, fetchImpl: assert.fail }).router());
  }

  for (const brand of ['aag', 'gat']) {
    const routes = [
      ['POST', 'order', 20, 400], // empty order fails input validation after the limiter
      ['POST', 'order/test/offers', 120, 403],
      ['GET', 'order/test', 60, 404],
      ['POST', 'order/test/tracked', 60, 200],
      ['GET', 'account/test', 60, 403],
      ['POST', 'account/test/cancel', 20, 403],
    ];
    if (brand === 'aag') routes.push(['POST', 'order/test/upgrade', 120, 403]);

    for (const [method, path, max, status] of routes) {
      const url = '/api/' + brand + '/' + path;
      await t.test(method + ' ' + url, async () => {
        const send = xff => request(app, method, url, xff);
        for (let i = 1; i <= max; i++) {
          const res = await send(alice + ', ' + proxy);
          assert.equal(res.statusCode, status, 'attempt ' + i);
          if (i === 1) assert.equal(res.getHeader('RateLimit-Policy'), max + ';w=600');
          assert.equal(Number(res.getHeader('RateLimit-Remaining')), max - i);
        }
        assert.equal((await send(alice + ', ' + proxy)).statusCode, 429);
        // A different proxy chain still represents the same visitor.
        assert.equal((await send('  ' + alice + ' , 10.0.0.2, ' + proxy)).statusCode, 429);
        const other = await send(bob + ', ' + proxy);
        assert.equal(other.statusCode, status);
        assert.equal(Number(other.getHeader('RateLimit-Remaining')), max - 1);
        assert.equal((await send()).statusCode, status);
        assert.equal(Number((await send(proxy)).getHeader('RateLimit-Remaining')), max - 2);
      });
    }

    await t.test(brand + ' stores the first forwarded IP', async () => {
      const buyer = { option: 'trial', agree: true, email: 'buyer@example.invalid', phone: '5125550100',
        firstName: 'Test', lastName: 'Buyer', shipping: { address1: '1 Main St', city: 'Austin', state: 'TX', zip: '78701' } };
      const res = await request(app, 'POST', '/api/' + brand + '/order', '  ' + bob + ' , 10.0.0.2, ' + proxy, buyer);
      assert.equal(res.statusCode, 200);
      assert.deepEqual((await db.query('SELECT ip FROM ' + brand + '_orders')).rows, [{ ip: bob }]);
    });
  }
  const output = stderr.mock.calls.map(call => String(call.arguments[0])).join('');
  assert.doesNotMatch(output, /ValidationError|ERR_ERL_UNEXPECTED_X_FORWARDED_FOR/);
});
