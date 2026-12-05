# video-5-benchmarks - "the receipt episode"

Data and scripts for the video **"My AI Server Saved Me $52. Claude Would Charge $597."**
(Douglas AI - GNG Globetech). The episode audits a home AI server's token-savings meter:
what it counts, whether its built-in price card matches the vendors' published rates, and
what the same token workload would cost at OpenAI, Claude, Grok, and Meta's published prices.

## Contents

| File | What it is |
|---|---|
| `BENCH-PLAN.md` | The plan: what the meter counts, method, honesty breaks, deliverables |
| `RESEARCH.md` | Every rate used, with official sources and fetch dates (2026-12-04) |
| `savings-api-snapshot-2026-12-04.json` | Raw dashboard capture: per-model token bands + the price card + the $52.21 total |
| `token-savings-raw-2026-12-04.json` | The raw meter file (per-config base/peak token bands) |
| `recompute-receipt.py` | The audit: rebuilds the meter's math from bands x rates, then re-bills the same bands under five foreign price cards |
| `recompute-RESULTS.md` | Results: audit-to-the-cent table, the five-way receipt table, break-even table |
| `receipt-by-vendor.csv` | The same numbers as CSV (incl. break-even payback rows) |

## Headline numbers (as measured 2026-12-04)

- Receipt: **$52.21** since Oct 30 2026 (35.6 days), glm-5.3-flash daily driver:
  42.98M input / 1,340.0M cached / 4.38M output / 6,237 requests = $48.84 (82% cache reads)
- Same bands billed at published rates: Z.ai $48.84 - OpenAI budget $19.89 - OpenAI mid
  $263.74 - **Meta Muse Wonder $527.47** - Claude Sonnet $596.61 - Grok $782.23 -
  Claude Opus $994.35 - OpenAI flagship short-ctx $1,054.95 (long-ctx $2,022.34)
- Break-even ($3,100 rig + $877/yr power): vs Z.ai rates the rig **loses $376/yr**;
  vs Claude Sonnet 7.1 months; vs OpenAI flagship long-context 1.9 months

## Method notes

- Every number is measured from the live dashboard (read-only GET) or cited in RESEARCH.md
  with its source and fetch date. The audit reproduces the dashboard's own math to the cent
  (max delta 5e-7).
- The card audit found: Z.ai rows match vendor pages exactly; DeepSeek's peak band is an
  exact 2x multiplier matching DeepSeek's published table; the MiniMax row has drifted
  (~$0.06 exposure); four local-only model configs are unpriced (no API sells them).
- Conservative choices are disclosed: Anthropic cache-write premium not charged, Grok's
  >200K surcharge disclosed but not added, vendor tokenizers may differ.

Engine: Project Maya (open-source, self-hosted) on 8x Tesla V100.
