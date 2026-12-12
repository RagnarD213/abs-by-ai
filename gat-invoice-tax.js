'use strict';

// Stripe SDK 14 uses the 2023-10-16 Invoice fields. Keep pricing independent of any
// hard-coded rate and reject incomplete calculations, unexpected credits or inclusive prices.
function invoiceAmounts(invoice, base, requireTax = false) {
  const enabled = invoice.automatic_tax?.enabled === true;
  if ((requireTax || enabled) && (!enabled || invoice.automatic_tax.status !== 'complete')) {
    throw new Error('Stripe has not completed the tax calculation');
  }
  if (enabled && (!Array.isArray(invoice.total_tax_amounts) || invoice.currency !== 'usd')) {
    throw new Error('Missing USD invoice tax breakdown');
  }
  const rows = invoice.total_tax_amounts || [];
  const tax = rows.reduce((sum, row) => {
    if (row.inclusive || !Number.isSafeInteger(row.amount) || row.amount < 0) {
      throw new Error('Unexpected invoice tax amount');
    }
    return sum + row.amount;
  }, 0);
  const total = base + tax;
  if (invoice.amount_due !== total || (enabled && (invoice.total !== total || invoice.subtotal_excluding_tax !== base))) {
    throw new Error('Invoice subtotal, tax and amount due do not reconcile');
  }
  return {base, tax, total};
}

function testTaxCode(env, kind) {
  const code = env['GAT_TEST_TAX_CODE_' + kind];
  if (!/^txcd_[0-9]{8}$/.test(code || '')) throw new Error('Missing test product tax code for ' + kind);
  return code;
}

async function shopifyInvoiceTax(stripe, invoice) {
  const taxLines = [];
  for (const row of invoice.total_tax_amounts || []) {
    if (!row.amount) continue;
    const rate = typeof row.tax_rate === 'string' ? await stripe.taxRates.retrieve(row.tax_rate) : row.tax_rate;
    if (!rate || !Number.isFinite(rate.percentage)) throw new Error('Missing Stripe tax jurisdiction');
    taxLines.push({
      title: [rate.display_name, rate.jurisdiction].filter(Boolean).join(' - '),
      rate: rate.percentage / 100,
      priceSet: {shopMoney: {amount: (row.amount / 100).toFixed(2), currencyCode: 'USD'}}
    });
  }
  return taxLines;
}

module.exports = {invoiceAmounts, testTaxCode, shopifyInvoiceTax};
