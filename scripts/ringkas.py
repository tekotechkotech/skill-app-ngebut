#!/usr/bin/env python3
"""Ringkas satu atau beberapa laporan Lighthouse JSON (median) agar hemat token."""
import json, statistics, sys

if len(sys.argv) < 2:
    sys.exit("Pakai: ringkas.py lh1.json [lh2.json ...]")
runs = [json.load(open(p, encoding="utf-8")) for p in sys.argv[1:]]

def median(values):
    values = [v for v in values if v is not None]
    return round(statistics.median(values), 3) if values else None

def metric(key):
    return median(r["audits"].get(key, {}).get("numericValue") for r in runs)

savings = {}
for r in runs:
    for key, audit in r["audits"].items():
        ms = (audit.get("metricSavings") or {}).get("LCP", 0)
        if ms > 0:
            savings.setdefault(key, []).append(ms)

print(json.dumps({
    "jumlah_run": len(runs),
    "skor": median(r["categories"]["performance"].get("score") for r in runs),
    "lcp_ms": metric("largest-contentful-paint"),
    "cls": metric("cumulative-layout-shift"),
    "tbt_ms": metric("total-blocking-time"),
    "hemat_lcp_ms": sorted(((k, median(v)) for k, v in savings.items()), key=lambda x: -x[1])[:5],
}))
