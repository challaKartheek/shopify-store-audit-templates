#!/usr/bin/env python3
"""
Quickstart: Enrich Shopify / WooCommerce store domains via Apify REST API
Actor: https://apify.com/unique_dev/ecom-pain-xray-actor
Free single-store tool: https://ecom-xray-free-audit-v4u6sbg3va-uc.a.run.app/

Usage:
  export APIFY_TOKEN="apify_api_..."
  python3 examples/python-audit.py nativecos.com brooklinen.com
"""

import json
import os
import sys
import urllib.request

token = os.environ.get("APIFY_TOKEN")
if not token:
    print("Error: Set APIFY_TOKEN environment variable first.", file=sys.stderr)
    sys.exit(1)

target_domains = sys.argv[1:] or ["nativecos.com", "brooklinen.com"]
url = "https://api.apify.com/v2/acts/unique_dev~ecom-pain-xray-actor/run-sync-get-dataset-items"

payload = json.dumps(
    {
        "mode": "enrich_domains",
        "targetDomains": target_domains,
        "includeMobileSpeedAudit": False,
        "maxResults": len(target_domains),
    }
).encode("utf-8")

req = urllib.request.Request(
    url,
    data=payload,
    headers={
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    },
    method="POST",
)

with urllib.request.urlopen(req, timeout=180) as resp:
    rows = json.loads(resp.read().decode("utf-8"))

for row in rows:
    print(
        json.dumps(
            {
                "domain": row.get("domain"),
                "platform": row.get("platform"),
                "appsDetected": row.get("appsDetected"),
                "estRealMonthlyRevUsd": row.get("estRealMonthlyRevUsd"),
                "dmarcStatus": row.get("dmarcStatus"),
                "painScore": row.get("painScore"),
                "estMonthlyLeakUsd": row.get("estMonthlyLeakUsd"),
                "personalizationHook": row.get("personalizationHook"),
            },
            indent=2,
        )
    )
