# Shopify & WooCommerce Store Audit Templates (Clay, n8n, Node.js, Python & MCP)

[![Apify Actor](https://img.shields.io/badge/Apify-Shopify%20Store%20Leads%20Scraper-00C278?logo=apify)](https://apify.com/unique_dev/ecom-pain-xray-actor)
[![Free Live Store Audit](https://img.shields.io/badge/Try%20Free-Live%20Single--Store%20Audit-2563EB)](https://ecom-xray-free-audit-v4u6sbg3va-uc.a.run.app/)
[![License: MIT](https://img.shields.io/badge/License-MIT-slate.svg)](./LICENSE)

Ready-to-import **Clay enrichment templates**, **n8n automation workflows**, **Claude / Cursor MCP configs**, and **Node.js / Python API scripts** for the **[Shopify Store Leads Scraper: Revenue, App Detector & Audit](https://apify.com/unique_dev/ecom-pain-xray-actor)** Apify Actor.

> **Want to inspect 1 store for free right now (no signup)?**
> Run an instant live X-Ray audit on any Shopify or WooCommerce store:
> **[Free Single-Store Live Audit Tool →](https://ecom-xray-free-audit-v4u6sbg3va-uc.a.run.app/)**
> ([Shopify App Detector](https://ecom-xray-free-audit-v4u6sbg3va-uc.a.run.app/shopify-app-detector) · [DMARC & SPF Checker](https://ecom-xray-free-audit-v4u6sbg3va-uc.a.run.app/shopify-dmarc-checker) · [Revenue Estimator](https://ecom-xray-free-audit-v4u6sbg3va-uc.a.run.app/shopify-revenue-estimator) · [Store Leads Alternative](https://ecom-xray-free-audit-v4u6sbg3va-uc.a.run.app/store-leads-alternative) · [WooCommerce Leads](https://ecom-xray-free-audit-v4u6sbg3va-uc.a.run.app/woocommerce-leads))

---

## Why Use This Instead of Static Databases (Store Leads / BuiltWith)?

Static e-commerce databases sell stale CSVs that often include parked or password-protected stores and provide zero outbound hooks. The **[Shopify Store Leads Scraper](https://apify.com/unique_dev/ecom-pain-xray-actor)** verifies every store **live on demand** and returns verified revenue leaks ready for cold email:

| Signal | Static Databases ($75–$295/mo) | Shopify Store Leads Scraper (Pay-Per-Event) |
| :--- | :--- | :--- |
| **Live Storefront Check** | Often includes dead / parked stores | Live HTTP verification — dead/parked stores billed **$0** |
| **Shopify App & Pixel Detector** | Stale snapshots | Live detection of 30+ apps (Klaviyo, Rebuy, Recharge, Gorgias, Yotpo, Judge.me, Okendo, Triple Whale) + 5 ad pixels + CAPI |
| **Real Revenue Triangulation** | Traffic guesses | Verified 7d & 30d review velocity × live catalog AOV + Shopify Plus floor |
| **Actionable Pain Audits** | Not included | Hero OOS SKU URLs, DMARC/SPF/DKIM deliverability failures, Missing Meta/TikTok CAPI, Slow Mobile LCP (optional CrUX/PSI) |
| **Cold Email Personalization** | Manual research | Pre-written `personalizationHook` + `estMonthlyLeakUsd` + `brokenEvidenceUrl` per store |
| **Pricing** | Monthly subscription lock-in | **$0.025 / verified store** (10%–30% Apify tier discounts, $0 monthly fee) |

---

## One-Click Pre-Configured Apify Tasks

Launch any of these pre-filtered public Apify Tasks directly without writing JSON:

| Use Case / ICP | Pre-Configured Public Task | Target Buyer |
| :--- | :--- | :--- |
| **US Shopify D2C Leads** | [`unique_dev/shopify-d2c-leads-us`](https://apify.com/unique_dev/shopify-d2c-leads-us) | E-commerce agencies, SaaS sales teams |
| **Klaviyo + Failing DMARC Leads** | [`unique_dev/klaviyo-dmarc-deliverability-leads`](https://apify.com/unique_dev/klaviyo-dmarc-deliverability-leads) | Email marketing & Klaviyo retention agencies |
| **Slow Mobile LCP (< 50 Lighthouse)** | [`unique_dev/shopify-slow-mobile-lcp-cro-leads`](https://apify.com/unique_dev/shopify-slow-mobile-lcp-cro-leads) | CRO & Shopify speed optimization agencies |
| **Hero OOS & Missing CAPI Leads** | [`unique_dev/shopify-hero-oos-missing-capi-leads`](https://apify.com/unique_dev/shopify-hero-oos-missing-capi-leads) | Paid media (Meta/TikTok) & inventory ops agencies |
| **Clay & CRM Direct Enrichment (Mode B)** | [`unique_dev/clay-direct-store-enrichment-xray`](https://apify.com/unique_dev/clay-direct-store-enrichment-xray) | RevOps, Clay tables, HubSpot/Salesforce enrichment |
| **WooCommerce Store Leads (US & UK)** | [`unique_dev/woocommerce-store-leads-us-uk`](https://apify.com/unique_dev/woocommerce-store-leads-us-uk) | WooCommerce & WordPress agencies |

---

## What's Included in This Repo

- **[`clay/`](./clay/clay-enrichment-guide.md)** — Step-by-step Clay.com Mode B direct domain enrichment setup (`clay/mode-b-input.json`) to turn any list of store domains into revenue estimates, app stack, DMARC status, and cold-email personalization hooks.
- **[`n8n/`](./n8n/klaviyo-dmarc-leads-workflow.json)** — Importable n8n workflow that triggers the Klaviyo + DMARC Deliverability Apify Task on a schedule, filters for high-pain verified stores (`painScore >= 30`), and routes leads to Slack or Google Sheets.
- **[`examples/`](./examples/)** — Copy-paste **[Node.js (`node-audit.mjs`)](./examples/node-audit.mjs)** and **[Python (`python-audit.py`)](./examples/python-audit.py)** scripts using the official Apify REST API (`APIFY_TOKEN`).
- **[`mcp/`](./mcp/claude-desktop-config.json)** — Ready-to-paste **Apify MCP Server** config so Claude Desktop, Cursor, or Antigravity can audit Shopify stores directly in chat.

---

## Quickstart (30 Seconds)

### 1. Test 1 Store Free in Browser
Open **[https://ecom-xray-free-audit-v4u6sbg3va-uc.a.run.app/](https://ecom-xray-free-audit-v4u6sbg3va-uc.a.run.app/)** and enter any Shopify or WooCommerce domain (e.g., `nativecos.com` or `gymshark.com`).

### 2. Run Bulk Discovery or Enrichment via Node.js
```bash
export APIFY_TOKEN="apify_api_your_token_here"
node examples/node-audit.mjs nativecos.com brooklinen.com allbirds.com
```

### 3. Run via Python
```bash
export APIFY_TOKEN="apify_api_your_token_here"
python3 examples/python-audit.py nativecos.com brooklinen.com allbirds.com
```

---

## Sample Output Fields (Mode A & Mode B)

Every verified store row pushed to your Apify Dataset includes:

```json
{
  "domain": "nativecos.com",
  "storeName": "Native",
  "platform": "shopify",
  "isLive": true,
  "appsDetected": ["yotpo", "rebuy"],
  "skuCount": 514,
  "oosSkuCount": 57,
  "heroOosCount": 1,
  "dmarcStatus": "p_none",
  "spfStatus": "valid",
  "dkimConfigured": true,
  "painScore": 34,
  "primaryPainType": "hero_oos",
  "painFlags": ["HERO_OOS", "DMARC_P_NONE"],
  "estMonthlyLeakUsd": 1000,
  "brokenEvidenceUrl": "https://www.nativecos.com/products/body-wash-discovery-3-pack",
  "personalizationHook": "As a growing storefront (~$16,000/mo est. floor), 1 top hero SKU is currently out of stock (est. ~$1,000/mo revenue leak)."
}
```

---

## Useful Links

- **Apify Actor Store Page:** [https://apify.com/unique_dev/ecom-pain-xray-actor](https://apify.com/unique_dev/ecom-pain-xray-actor)
- **Free Single-Store Live X-Ray Tool:** [https://ecom-xray-free-audit-v4u6sbg3va-uc.a.run.app/](https://ecom-xray-free-audit-v4u6sbg3va-uc.a.run.app/)
- **Clay Direct Enrichment Task (Mode B):** [https://apify.com/unique_dev/clay-direct-store-enrichment-xray](https://apify.com/unique_dev/clay-direct-store-enrichment-xray)
