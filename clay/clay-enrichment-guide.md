# Clay.com Direct Store Enrichment Guide (Mode B)

Enrich any Clay table of Shopify or WooCommerce domains with **live detected apps**, **estimated monthly revenue**, **DMARC/SPF/DKIM deliverability status**, **hero out-of-stock SKU URLs**, and a **ready-to-send cold email `personalizationHook`** at **$0.025 per verified store** (dead/parked domains are automatically skipped and never billed).

## Option 1: Use the Native Apify Integration in Clay

1. In your Clay table containing a `Domain` column, click **Add Enrichment → Apify → Run Actor**.
2. Select Actor: **`unique_dev/ecom-pain-xray-actor`** (or Task ID **`fwTrhXyfozRVReh2N`** — [`unique_dev/clay-direct-store-enrichment-xray`](https://apify.com/unique_dev/clay-direct-store-enrichment-xray)).
3. Paste the following JSON input and map `{{Domain}}` to your Clay column:

```json
{
  "mode": "enrich_domains",
  "targetDomains": ["{{Domain}}"],
  "includeMobileSpeedAudit": false,
  "maxResults": 1
}
```

> **Tip:** Leave `includeMobileSpeedAudit: false` for fast enrichment ($0.025/store) unless you are pitching CRO/speed optimization agencies (enabling Google PageSpeed/CrUX adds $0.025/store for live mobile LCP + Lighthouse score).

## Option 2: HTTP API Column in Clay (Synchronous Dataset Return)

If you prefer Clay's **HTTP API** enrichment column:

- **Method:** `POST`
- **Endpoint:** `https://api.apify.com/v2/actor-tasks/fwTrhXyfozRVReh2N/run-sync-get-dataset-items?token=YOUR_APIFY_TOKEN`
- **Headers:** `Content-Type: application/json`
- **Body:**
  ```json
  {
    "mode": "enrich_domains",
    "targetDomains": ["{{Domain}}"],
    "includeMobileSpeedAudit": false,
    "maxResults": 1
  }
  ```

## Recommended Clay Columns to Extract

Map these fields from the first item in the returned array (`body[0]`):

- `storeName` — Verified brand name
- `platform` — `shopify` or `woocommerce`
- `appsDetected` — Comma-joined tech stack (Klaviyo, Rebuy, Recharge, Gorgias, Yotpo, Judge.me, etc.)
- `estRealMonthlyRevUsd` — Triangulated monthly revenue (USD)
- `dmarcStatus` — `missing`, `p_none`, `p_quarantine`, or `p_reject`
- `painScore` — Quantified operational pain score (`0–100`)
- `primaryPainType` — `hero_oos`, `dmarc_deliverability`, `missing_capi`, `slow_mobile_lcp`, or `no_email_sms_capture`
- `estMonthlyLeakUsd` — Conservative estimated monthly revenue leak (USD)
- `brokenEvidenceUrl` — Exact out-of-stock hero product URL or audited landing page
- `personalizationHook` — Drop straight into Smartlead, Instantly, or Claygent email copy!

## Try One Store Free First

Test any domain before bulk-enriching your table:
**[https://ecom-xray-free-audit-v4u6sbg3va-uc.a.run.app/](https://ecom-xray-free-audit-v4u6sbg3va-uc.a.run.app/)**
