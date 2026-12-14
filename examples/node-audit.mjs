#!/usr/bin/env node
/**
 * Quickstart: Enrich Shopify / WooCommerce store domains via Apify REST API
 * Actor: https://apify.com/unique_dev/ecom-pain-xray-actor
 * Free single-store tool: https://ecom-xray-free-audit-v4u6sbg3va-uc.a.run.app/
 *
 * Usage:
 *   export APIFY_TOKEN="apify_api_..."
 *   node examples/node-audit.mjs nativecos.com brooklinen.com
 */

const token = process.env.APIFY_TOKEN;
if (!token) {
  console.error('Error: Set APIFY_TOKEN environment variable first.');
  process.exit(1);
}

const domains = process.argv.slice(2);
const targetDomains = domains.length > 0 ? domains : ['nativecos.com', 'brooklinen.com'];

const url =
  'https://api.apify.com/v2/acts/unique_dev~ecom-pain-xray-actor/run-sync-get-dataset-items';

const response = await fetch(url, {
  method: 'POST',
  headers: {
    Authorization: `Bearer ${token}`,
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({
    mode: 'enrich_domains',
    targetDomains,
    includeMobileSpeedAudit: false,
    maxResults: targetDomains.length,
  }),
});

if (!response.ok) {
  console.error(`Apify API error: HTTP ${response.status}`, await response.text());
  process.exit(1);
}

const rows = await response.json();
for (const row of rows) {
  console.log({
    domain: row.domain,
    platform: row.platform,
    appsDetected: row.appsDetected,
    estRealMonthlyRevUsd: row.estRealMonthlyRevUsd,
    dmarcStatus: row.dmarcStatus,
    painScore: row.painScore,
    estMonthlyLeakUsd: row.estMonthlyLeakUsd,
    personalizationHook: row.personalizationHook,
  });
}
