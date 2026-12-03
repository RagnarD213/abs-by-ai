#!/usr/bin/env node
/**
 * Read-only Google Ads policy triage and deep domain evidence packet builder.
 *
 * Gear 1 (Fast Triage, ~3 seconds):
 *   node .claude/skills/ads-compliance/scripts/triage.js
 *   node .claude/skills/ads-compliance/scripts/triage.js --campaign 24453238073
 *   node .claude/skills/ads-compliance/scripts/triage.js --ad 831186217897
 *
 * Gear 2 (Deep Evidence Packet for Multi-AI Investigation, ~15-30 seconds):
 *   node .claude/skills/ads-compliance/scripts/triage.js --campaign 24453238073 --deep --out /tmp/ads-case
 *
 * Strictly read-only: never mutates Google Ads, DNS, WordPress, or Gmail.
 */

const dns = require('dns').promises;
const fs = require('fs');
const path = require('path');
const tls = require('tls');

const REPO_ROOT = path.resolve(__dirname, '../../../..');
const ads = require(path.join(REPO_ROOT, 'scripts/ads/api/client.js'));

function parseArgs(argv) {
  const out = { campaignId: null, adId: null, deep: false, outDir: null, json: false };
  for (let i = 0; i < argv.length; i++) {
    const a = argv[i];
    if (a === '--campaign' && argv[i + 1]) out.campaignId = String(argv[++i]).trim();
    else if (a === '--ad' && argv[i + 1]) out.adId = String(argv[++i]).trim();
    else if (a === '--deep') out.deep = true;
    else if (a === '--out' && argv[i + 1]) out.outDir = path.resolve(argv[++i]);
    else if (a === '--json') out.json = true;
  }
  return out;
}

function fmtDate(d) {
  return d.toISOString().slice(0, 19).replace('T', ' ');
}

async function fetchWithTimeout(url, opts = {}, ms = 8000) {
  const ac = new AbortController();
  const t = setTimeout(() => ac.abort(), ms);
  try {
    return await fetch(url, { ...opts, signal: ac.signal });
  } finally {
    clearTimeout(t);
  }
}

async function traceRedirects(startUrl, maxHops = 6) {
  const hops = [];
  let cur = startUrl;
  for (let i = 0; i < maxHops; i++) {
    try {
      const r = await fetchWithTimeout(cur, { redirect: 'manual', method: 'GET' }, 7000);
      const loc = r.headers.get('location');
      hops.push({
        url: cur,
        status: r.status,
        location: loc || null,
        server: r.headers.get('server') || null,
      });
      if (loc && r.status >= 300 && r.status < 400) {
        cur = new URL(loc, cur).toString();
        continue;
      }
      break;
    } catch (e) {
      hops.push({ url: cur, error: e.message });
      break;
    }
  }
  return hops;
}

function checkTlsCert(hostname) {
  return new Promise((resolve) => {
    const sock = tls.connect(
      { host: hostname, port: 443, servername: hostname, rejectUnauthorized: false, timeout: 5000 },
      () => {
        const cert = sock.getPeerCertificate();
        const authorized = sock.authorized;
        const authErr = sock.authorizationError || null;
        sock.end();
        resolve({
          authorized,
          authorizationError: authErr,
          subject: cert && cert.subject ? cert.subject.CN : null,
          issuer: cert && cert.issuer ? cert.issuer.O || cert.issuer.CN : null,
          validTo: cert ? cert.valid_to : null,
        });
      }
    );
    sock.on('error', (e) => resolve({ authorized: false, error: e.message }));
    sock.on('timeout', () => {
      sock.destroy();
      resolve({ authorized: false, error: 'TLS timeout' });
    });
  });
}

async function checkYoutubePrivacy(videoId) {
  const url = `https://www.youtube.com/oembed?url=https://www.youtube.com/watch?v=${encodeURIComponent(videoId)}&format=json`;
  try {
    const r = await fetchWithTimeout(url, {}, 6000);
    if (r.status === 200) {
      const j = await r.json();
      return { videoId, status: 200, visibility: 'public_or_unlisted', title: j.title || null };
    }
    return { videoId, status: r.status, visibility: r.status === 401 || r.status === 403 ? 'private_or_blocked' : 'unavailable' };
  } catch (e) {
    return { videoId, error: e.message };
  }
}

async function auditDomainDeep(targetUrl) {
  const u = new URL(targetUrl);
  const host = u.hostname.replace(/^www\./i, '');
  const report = {
    targetUrl,
    apexDomain: host,
    redirects: {},
    tls: {},
    robotsTxt: null,
    sitemaps: [],
    externalScriptDomains: [],
    tagIds: [],
    crtSubdomains: [],
  };

  report.redirects[targetUrl] = await traceRedirects(targetUrl);
  report.redirects[`http://${host}/`] = await traceRedirects(`http://${host}/`);
  report.redirects[`https://www.${host}/`] = await traceRedirects(`https://www.${host}/`);
  report.tls[host] = await checkTlsCert(host);

  try {
    const res = await fetchWithTimeout(targetUrl, { redirect: 'follow' }, 8000);
    const html = await res.text();
    const srcMatches = [...html.matchAll(/<(?:script|iframe)[^>]+src=["']([^"']+)["']/gi)].map((m) => m[1]);
    const extHosts = new Set();
    for (const s of srcMatches) {
      try {
        const su = new URL(s, targetUrl);
        if (!su.hostname.endsWith(host)) extHosts.add(su.hostname);
      } catch (_) {}
    }
    report.externalScriptDomains = [...extHosts].sort();
    const tags = new Set([...html.matchAll(/\b(?:G-[A-Z0-9]{6,}|GTM-[A-Z0-9]{4,}|GT-[A-Z0-9]{4,}|AW-[0-9]{6,})\b/g)].map((m) => m[0]));
    report.tagIds = [...tags].sort();
  } catch (e) {
    report.htmlFetchError = e.message;
  }

  try {
    const r = await fetchWithTimeout(`https://${host}/robots.txt`, { redirect: 'follow' }, 6000);
    if (r.ok) {
      const txt = await r.text();
      report.robotsTxt = txt.slice(0, 2000);
      const smUrls = [...txt.matchAll(/^Sitemap:\s*(\S+)/gim)].map((m) => m[1]);
      const candidates = [...new Set([...smUrls, `https://${host}/sitemap.xml`, `https://${host}/sitemap_index.xml`])];
      for (const sm of candidates) {
        try {
          const sr = await fetchWithTimeout(sm, { redirect: 'manual' }, 6000);
          report.sitemaps.push({ url: sm, status: sr.status, location: sr.headers.get('location') || null });
        } catch (se) {
          report.sitemaps.push({ url: sm, error: se.message });
        }
      }
    }
  } catch (e) {
    report.robotsError = e.message;
  }

  const names = new Set();
  for (let attempt = 0; attempt < 2 && !names.size; attempt++) {
    try {
      const cr = await fetchWithTimeout(
        `https://crt.sh/?q=%25.${encodeURIComponent(host)}&output=json`,
        { headers: { 'User-Agent': 'Mozilla/5.0 (compatible; AdsComplianceAudit/1.0)' } },
        28000
      );
      if (cr.ok) {
        const cj = await cr.json();
        for (const row of cj) {
          for (const raw of String(row.name_value || '').split('\n')) {
            const clean = raw.trim().toLowerCase().replace(/^\*\./, '');
            if (clean && (clean === host || clean.endsWith('.' + host))) names.add(clean);
          }
        }
      } else {
        report.crtError = `crt.sh HTTP ${cr.status}`;
      }
    } catch (e) {
      report.crtError = e.message;
    }
  }
  try {
    const ht = await fetchWithTimeout(`https://api.hackertarget.com/hostsearch/?q=${encodeURIComponent(host)}`, {}, 8000);
    if (ht.ok) {
      const txt = await ht.text();
      if (!txt.startsWith('error') && !txt.includes('API count exceeded')) {
        for (const line of txt.split('\n')) {
          const clean = line.split(',')[0].trim().toLowerCase();
          if (clean && (clean === host || clean.endsWith('.' + host))) names.add(clean);
        }
      }
    }
  } catch (_) {}

  if (names.size) {
    delete report.crtError;
    const subs = [...names].sort().slice(0, 60);
    const subChecks = await Promise.all(
      subs.map(async (sub) => {
        let dnsStatus = 'NXDOMAIN_OR_NO_RECORD';
        try {
          const addrs = await dns.resolve4(sub);
          if (addrs && addrs.length) dnsStatus = `A:${addrs.join(',')}`;
        } catch (_) {
          try {
            const cnames = await dns.resolveCname(sub);
            if (cnames && cnames.length) dnsStatus = `CNAME:${cnames.join(',')}`;
          } catch (__) {}
        }
        let httpsHop = null;
        if (dnsStatus !== 'NXDOMAIN_OR_NO_RECORD') {
          const hops = await traceRedirects(`https://${sub}/`, 3);
          httpsHop = hops[0] || null;
        }
        return { hostname: sub, dns: dnsStatus, httpsFirstHop: httpsHop };
      })
    );
    report.crtSubdomains = subChecks;
  }

  return report;
}

async function run() {
  const opts = parseArgs(process.argv.slice(2));
  const whereParts = [];
  if (opts.campaignId) whereParts.push(`campaign.id = ${Number(opts.campaignId)}`);
  if (opts.adId) whereParts.push(`ad_group_ad.ad.id = ${Number(opts.adId)}`);

  const statusFilter =
    opts.campaignId || opts.adId
      ? `ad_group_ad.status IN ('ENABLED', 'PAUSED', 'REMOVED')`
      : `ad_group_ad.status != 'REMOVED' AND campaign.status != 'REMOVED'`;

  const adWhere = [statusFilter, ...whereParts].join(' AND ');

  const adRows = await ads.search(`
    SELECT
      campaign.id,
      campaign.name,
      campaign.status,
      campaign.serving_status,
      campaign.primary_status,
      campaign.primary_status_reasons,
      campaign.bidding_strategy_type,
      campaign.target_spend.cpc_bid_ceiling_micros,
      ad_group.id,
      ad_group.name,
      ad_group.status,
      ad_group_ad.ad.id,
      ad_group_ad.ad.name,
      ad_group_ad.ad.type,
      ad_group_ad.status,
      ad_group_ad.primary_status,
      ad_group_ad.primary_status_reasons,
      ad_group_ad.ad.final_urls,
      ad_group_ad.ad.responsive_search_ad.headlines,
      ad_group_ad.ad.responsive_search_ad.descriptions,
      ad_group_ad.policy_summary.approval_status,
      ad_group_ad.policy_summary.review_status,
      ad_group_ad.policy_summary.policy_topic_entries
    FROM ad_group_ad
    WHERE ${adWhere}
  `);

  const flaggedOrTargeted =
    opts.campaignId || opts.adId
      ? adRows
      : adRows.filter((r) => {
          const ps = r.adGroupAd && r.adGroupAd.policySummary;
          const app = ps && ps.approvalStatus;
          const topics = (ps && ps.policyTopicEntries) || [];
          return app !== 'APPROVED' || topics.length > 0;
        });

  const targetCampaignIds = [...new Set(flaggedOrTargeted.map((r) => r.campaign.id))];
  const assetViews = [];
  const recentChanges = [];
  const youtubeChecks = [];
  const seenYt = new Set();

  const now = new Date();
  const start14d = new Date(now.getTime() - 14 * 24 * 3600 * 1000);
  const tomorrow = new Date(now.getTime() + 24 * 3600 * 1000);

  for (const cid of targetCampaignIds) {
    const av = await ads.search(`
      SELECT
        campaign.id,
        ad_group_ad.ad.id,
        ad_group_ad_asset_view.field_type,
        ad_group_ad_asset_view.enabled,
        ad_group_ad_asset_view.policy_summary,
        asset.id,
        asset.name,
        asset.text_asset.text,
        asset.youtube_video_asset.youtube_video_id
      FROM ad_group_ad_asset_view
      WHERE campaign.id = ${Number(cid)} AND ad_group_ad_asset_view.enabled = TRUE
    `);
    assetViews.push(...av);

    for (const row of av) {
      const ytId = row.asset && row.asset.youtubeVideoAsset && row.asset.youtubeVideoAsset.youtubeVideoId;
      if (ytId && !seenYt.has(ytId)) {
        seenYt.add(ytId);
        youtubeChecks.push(await checkYoutubePrivacy(ytId));
      }
    }

    if (opts.campaignId || opts.adId || targetCampaignIds.length <= 5) {
      const ch = await ads
        .search(`
          SELECT
            change_event.change_date_time,
            change_event.change_resource_type,
            change_event.change_resource_name,
            change_event.client_type,
            change_event.user_email,
            change_event.resource_change_operation,
            change_event.changed_fields
          FROM change_event
          WHERE change_event.change_date_time >= '${fmtDate(start14d)}'
            AND change_event.change_date_time <= '${fmtDate(tomorrow)}'
            AND change_event.campaign = 'customers/${ads.CID}/campaigns/${Number(cid)}'
          ORDER BY change_event.change_date_time DESC
          LIMIT 25
        `)
        .catch(() => []);
      recentChanges.push(...ch);
    }
  }

  const domainAudits = [];
  if (opts.deep) {
    const urls = new Set();
    for (const r of flaggedOrTargeted) {
      if (r.adGroupAd.status === 'REMOVED') continue;
      for (const u of (r.adGroupAd.ad && r.adGroupAd.ad.finalUrls) || []) urls.add(u);
    }
    for (const u of urls) {
      domainAudits.push(await auditDomainDeep(u));
    }
  }

  const packet = {
    generatedAt: new Date().toISOString(),
    accountId: ads.CID,
    filters: { campaignId: opts.campaignId, adId: opts.adId, deep: opts.deep },
    flaggedOrTargetedCount: flaggedOrTargeted.length,
    ads: flaggedOrTargeted,
    assetViews: assetViews.filter((a) => {
      if (opts.campaignId || opts.adId) return true;
      const ps = a.adGroupAdAssetView && a.adGroupAdAssetView.policySummary;
      return (ps && ps.approvalStatus !== 'APPROVED') || ((ps && ps.policyTopicEntries) || []).length > 0;
    }),
    youtubeChecks,
    recentChanges,
    domainAudits,
  };

  if (opts.outDir) {
    fs.mkdirSync(opts.outDir, { recursive: true });
    const jsonPath = path.join(opts.outDir, 'evidence-packet.json');
    fs.writeFileSync(jsonPath, JSON.stringify(packet, null, 2));
    const mdLines = [
      `# Google Ads Compliance Evidence Packet`,
      `- Generated: \`${packet.generatedAt}\``,
      `- Account: \`${ads.CID}\``,
      `- Matched Ads: \`${packet.ads.length}\``,
      ``,
      `## 1. Ads & Policy Topics`,
    ];
    for (const r of packet.ads) {
      const ps = r.adGroupAd.policySummary || {};
      mdLines.push(
        `- Campaign \`${r.campaign.id}\` (${r.campaign.name}, \`${r.campaign.status}\` / \`${r.campaign.primaryStatus}\`) | Ad Group \`${r.adGroup.id}\` (${r.adGroup.name}) | Ad \`${r.adGroupAd.ad.id}\` (\`${r.adGroupAd.status}\`): **${ps.approvalStatus || 'UNKNOWN'}** / \`${ps.reviewStatus || 'UNKNOWN'}\` | Final URLs: ${JSON.stringify(r.adGroupAd.ad.finalUrls || [])}`
      );
      for (const t of ps.policyTopicEntries || []) {
        mdLines.push(`  - Topic: \`${t.topic}\` (\`${t.type}\`) | Evidences: \`${JSON.stringify(t.evidences || [])}\``);
      }
    }
    if (packet.domainAudits.length) {
      mdLines.push(``, `## 2. Deep Domain & Subdomain Audit`);
      for (const d of packet.domainAudits) {
        const nx = d.crtSubdomains.filter((s) => s.dns === 'NXDOMAIN_OR_NO_RECORD').map((s) => s.hostname);
        const live = d.crtSubdomains.filter((s) => s.dns !== 'NXDOMAIN_OR_NO_RECORD');
        mdLines.push(
          `- Apex: \`${d.apexDomain}\` | TLS authorized: \`${d.tls[d.apexDomain] && d.tls[d.apexDomain].authorized}\``,
          `- Sitemaps checked: \`${JSON.stringify(d.sitemaps)}\``,
          `- External script hosts: \`${JSON.stringify(d.externalScriptDomains)}\``,
          `- Tag IDs: \`${JSON.stringify(d.tagIds)}\``,
          `- crt.sh active subdomains (${live.length}): \`${live.map((s) => s.hostname).join(', ')}\``,
          `- crt.sh NXDOMAIN historical subdomains (${nx.length}): \`${nx.join(', ')}\``
        );
      }
    }
    const mdPath = path.join(opts.outDir, 'EVIDENCE-SUMMARY.md');
    fs.writeFileSync(mdPath, mdLines.join('\n') + '\n');
    console.log(`Wrote ${jsonPath} and ${mdPath}`);
  }

  if (opts.json) {
    console.log(JSON.stringify(packet, null, 2));
    return;
  }

  console.log(`=== Google Ads Policy Triage (Account ${ads.CID}) ===`);
  if (!packet.ads.length) {
    console.log('No disapproved, limited, or policy-flagged ads found in active/paused campaigns.');
    return;
  }
  for (const r of packet.ads) {
    const ps = r.adGroupAd.policySummary || {};
    const cpcCap =
      r.campaign.targetSpend && r.campaign.targetSpend.cpcBidCeilingMicros
        ? ` (Max CPC cap $${(Number(r.campaign.targetSpend.cpcBidCeilingMicros) / 1e6).toFixed(2)})`
        : '';
    console.log(
      `\n[Campaign ${r.campaign.id}] ${r.campaign.name} (${r.campaign.status} / ${r.campaign.primaryStatus}${cpcCap})`
    );
    console.log(
      `  Ad ${r.adGroupAd.ad.id} (${r.adGroupAd.status} / ${r.adGroupAd.primaryStatus}) -> ${JSON.stringify(r.adGroupAd.ad.finalUrls || [])}`
    );
    console.log(`  Verdict: ${ps.approvalStatus || '-'} / ${ps.reviewStatus || '-'}`);
    for (const t of ps.policyTopicEntries || []) {
      console.log(`    * ${t.topic} (${t.type}) evidences=${JSON.stringify(t.evidences || [])}`);
    }
  }
  if (packet.youtubeChecks.length) {
    console.log('\nYouTube Video Visibility Checks:');
    for (const y of packet.youtubeChecks) console.log(`  * ${JSON.stringify(y)}`);
  }
  if (packet.recentChanges.length) {
    console.log(`\nRecent Change Events (${Math.min(5, packet.recentChanges.length)} of ${packet.recentChanges.length}):`);
    for (const c of packet.recentChanges.slice(0, 5)) {
      const ce = c.changeEvent;
      console.log(`  * ${ce.changeDateTime} | ${ce.changeResourceType} | ${ce.resourceChangeOperation} | ${ce.changedFields}`);
    }
  }
}

run()
  .catch((e) => {
    console.error('Triage failed:', e.message);
    process.exitCode = 1;
  })
  .finally(() => ads.close());
