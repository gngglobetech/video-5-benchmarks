# VIDEO 5 - RESEARCH.md - price cards with sources (all fetched 2026-12-04)

Method: official vendor pricing pages scraped through the self-hosted Firecrawl wrapper.
Every rate below is USD per 1M tokens. Fetch date for ALL rows: **2026-12-04** unless noted.

## 1. Z.ai (Maya's default card vendor) - OFFICIAL, docs.z.ai/guides/overview/pricing

| Model | Input | Cached input | Cached storage | Output |
|---|---|---|---|---|
| GLM-5.4 | $1.40 | $0.26 | Limited-time free | $4.40 |
| GLM-5.3 | $1.40 | $0.26 | Limited-time free | $4.40 |
| **GLM-5.3-Flash** | **$0.15** | **$0.03** | Limited-time free | **$0.50** |
| GLM-5.3-FlashX | $0.37 | $0.075 | Limited-time free | $1.25 |
| GLM-4.7-Flash / GLM-4.5-Flash | Free | Free | Free | Free |

- **AUDIT VERDICT: Maya's card matches Z.ai's live published rates EXACTLY**
  (glm-5.3-flash 0.15/0.03/0.50 and glm-5.3 1.4/0.26/4.4 - both rows to the penny).
- Corroboration: aipricecompare.org (GLM-5.3 $1.40/$0.26/$4.40, Nov 2026);
  layer3labs.io (same, "as of 2026-11-23"; GLM Coding Plan from $18/mo);
  pricepertoken.com (GLM-5.3-Flash "from $0.036/$0.082 via OpenRouter aggregators" -
  OpenRouter market rate, NOT the first-party rate the card uses; noted, not used).
- Note: GLM-5.4 exists at the same price as 5.3 (same-rate successor).

## 2. DeepSeek - OFFICIAL, api-docs.deepseek.com/quick_start/pricing

Model `deepseek-flash` (= DeepSeek-V4.1-Flash-1017), 1M context:

| Item | Off-peak | Peak |
|---|---|---|
| Input, cache hit | $0.003 | $0.006 |
| Input, cache miss | $0.15 | $0.30 |
| Output | $0.60 | $1.20 |

Peak hours 01:00-04:00 + 06:00-10:00 UTC Mon-Fri; **peak = exactly 2x off-peak on every
line** - which is precisely what Maya's card encodes as `peak: 2.0`.
- **AUDIT VERDICT: card matches published off-peak rates exactly; the engine's peak-band
  multiplier reproduces the dashboard's $2.76 DeepSeek line to the cent** (recompute
  verified in recompute-RESULTS.md).

## 3. MiniMax - platform.minimax.io (official) via aicost.tools + api.foo summaries

- MiniMax-M3 (current): **$0.30 in / $0.06 cached / $1.20 out** (<=512K tier), 1M ctx.
- M2.5 / M2.7 retired (closed to new users Oct 19 2026).
- Card says `minimax-m3.1-flash`: 0.15 / 0.015 / 0.60 - **exactly HALF the current M3
  list. No published rate found for an "M3.1-flash" SKU.**
- AUDIT VERDICT: UNVERIFIED - worst case the two MiniMax rows ($0.06 of the receipt) are
  understated by ~2x (~6 cents). Narrate as the one row that moved under the card.

## 4. OpenAI - OFFICIAL, developers.openai.com/api/docs/pricing (fetched via .md)

Flagship family (short-context tier; long-context ~2x input/output, cached ~2x):

| Model | Input | Cached in | Output |
|---|---|---|---|
| gpt-6.2-astra (frontier) | $8.00 | $0.40 | $40.00 |
| gpt-6.2-sol | $2.00 | $0.10 | $10.00 |
| gpt-6.1-terra | $1.00 | $0.05 | $5.00 |
| gpt-6-luna (budget) | $0.10 | $0.01 | $0.50 |
| gpt-5.5 | $5.00 | $0.50 | $30.00 |
| gpt-5.1 / gpt-5 | $1.25 | $0.125 | $10.00 |

Context: gpt-5.1 = 400K (llm-cost.io + ai-api-hub.com, Dec 2026). Long-context tier
kicks in above ~272K (gpt-5.5 row labeled "<272K context length"). Astra long-context:
$16 / $0.80 / $60. Batch = 50%. The receipt recompute uses SHORT-context standard rates
(conservative) and reports the long-context doubling where relevant.

## 5. Anthropic - OFFICIAL PDF "Claude Model Pricing - All Platforms",
   www-cdn.anthropic.com/files/4zrzovbb/website/5678bc2f5978e5bcd4f1fe7c14b2c72284dcf9f8.pdf
   **Prices effective May 12, 2026** (document states the effective date)

| Model (Claude API, standard, global) | Base input | Output | 5m cache write | 1h cache write | Cache hits |
|---|---|---|---|---|---|
| Claude Opus 4.7 | $5.00 | $25.00 | $6.25 | $10.00 | **$0.50** |
| Claude Sonnet 4.6 | $3.00 | $15.00 | $3.75 | $6.00 | **$0.30** |
| Claude Haiku 4.5 | $1.00 | $5.00 | $1.25 | $2.00 | **$0.10** |

- Cache hits = 10% of base input. US-only inference = 1.1x. Batch = 50%.
- Mapping note for the recompute: Maya's `input` band (cache misses) maps to base input
  at the BASE rate - i.e. we do NOT charge Anthropic's 1.25x cache-write premium, which
  understates a real Claude bill. Stated on screen as conservative.

## 6. xAI - OFFICIAL, docs.x.ai/developers/models + /developers/models/grok-4.7

- **grok-4.7** (flagship): **$2.00 in / $0.50 cached / $6.00 out**. Context 500K.
- "Higher context pricing: we charge different rates for requests which exceed the 200K
  context window" (search corroboration costbench.com: 2x = $4/$12 at >=200K).
- Avg cached/request on our receipt = 1.34B/6,237 = ~215K -> most requests would trip the
  surcharge. Recompute uses base rates; surcharge disclosed, not added.

## 7. Meta - the two-act story (UPDATED 2026-12-04: the Muse launch changed this section)

**Act 1 - the Llama API shutdown.** The first-party paid Llama API (api.llama.com) was
**shut down July 6, 2026**; every current Llama ships as free open weights
(cabina.ai/blog/llama-api-pricing/, Oct 2026 review; corroborated by activepieces.com).
Hosted (third-party, DeepInfra standard tier): Llama 4 Maverick (FP8, context 1,048,576):
**$0.20 in / $0.80 out, no published cache discount** -> receipt = $280.10 (kept in the CSV;
not on the episode card after the Muse update).

**Act 2 - Meta sells tokens again (the owner's catch).** Meta launched:
- **Muse** (personal AI agent, announced 2026-09-08): free tier (~100M tokens/week per eesel.ai),
  **$20/mo Power, $100/mo Maximum** consumer plans (reviewanddecide.com, layer3labs.io).
- **Muse Wonder / Muse Wonder Full** (frontier CLOSED models, announced 2026-10-12, built by
  Meta Superintelligence Labs; dev.meta.ai + Forbes + mindstudio.ai). Wonder Full has NO API -
  subscription-only via Muse Code ($50/$200/mo). Muse Code subscriptions default to
  Contributor mode (cheaper rates in exchange for training on your content).
- **Meta Model API, pay-as-you-go, Standard mode (OFFICIAL, dev.meta.ai/docs/pricing-rate-limits,
  fetched 2026-12-04): Muse Wonder `muse-wonder-1.0` = $4.00 in / $0.20 cached / $20.00 out
  per 1M. No long-context premium. No Contributor mode for Wonder.**
- Muse Spark 1.3: $1.25 / $0.15 / $4.25. Muse Ember: $0.10 / $0.004 / $0.50 up to 200K input
  (requests over 200K bill the LONG tier in full: $0.30 / $0.012 / $1.50).
- Episode receipt under Muse Wonder Standard: input 42.98M x 4.00 + cached 1,340.0M x 0.20 +
  output 4.38M x 20 = **$527.47 (10.80x Z.ai)**. Under Muse Ember: $11.85 (<=200K rates) /
  $35.54 (all requests at >200K rates - our avg request is ~215K cached tokens, so the honest
  Ember number is the higher one; both in the CSV).
- Muse Code subscription API keys are "for use with Muse Code only" (dev.meta.ai docs) - a
  subscription does NOT cover general Model API use. Strengthens the ch5 argument.

Episode framing (v2): Meta shut the open-model API, gave the weights away - and then came back
selling a CLOSED frontier model by the token and by subscription. The open weights are still
free; the new frontier is not. That is the updated ch7 beat.

## 8. Subscriptions (the counterfactual)

- ChatGPT Plus: **$20/mo**; Claude Pro: **$20/mo** (or $200/yr); each has a $100-200/mo
  top tier (crade.ai + howply.com + datalakehousehub.com comparisons, Oct-Nov 2026).
- What a sub does NOT include: an OpenAI-compatible endpoint for YOUR agent at 1M ctx,
  6,237 requests/5 weeks of autonomous tool use, model hot-swapping, or the four local
  models no API sells. (Vendor feature pages; limits change often - narrated as product
  shape, not as a measured number.)

## 9. Break-even inputs ([MEASURE] side)

- Rig cost basis: **$3,100** (owner-confirmed purchased price of the COMPLETE rig; do not
  use ep-4's ~$4,170 cards-only sold-median as the basis - that is today's value, the
  appreciation beat, not what was paid).
- Power: **$877/yr** - ep-4 RESULTS.md config-A row (667 W avg, $0.15/kWh stated).
- Receipt window: Oct 30 - Dec 4 2026 = 35.6 days (since 1793204307 -> capture 1796384400
  approx); $52.21 total. Annualized at Z.ai card rates: ~$535/yr.

## Source list (one line each)

1. https://docs.z.ai/guides/overview/pricing - Z.ai official (Dec 4 2026)
2. https://api-docs.deepseek.com/quick_start/pricing - DeepSeek official (Dec 4 2026)
3. https://platform.minimax.io/docs/pricing/overview + aicost.tools/llm-cost/minimax/minimax-m3/ - MiniMax (Dec 4 2026)
4. https://developers.openai.com/api/docs/pricing - OpenAI official (Dec 4 2026)
5. https://www-cdn.anthropic.com/files/4zrzovbb/website/5678bc2f5978e5bcd4f1fe7c14b2c72284dcf9f8.pdf - Anthropic official, eff. 2026-05-12 (Dec 4 2026)
6. https://docs.x.ai/developers/models/grok-4.7 - xAI official (Dec 4 2026)
7. https://cabina.ai/blog/llama-api-pricing/ + https://deepinfra.com/llama - Llama hosting (Dec 4 2026)
8. https://costbench.com/software/llm-api-providers/xai-api/ - Grok 200K surcharge corroboration (Oct 10 2026 dated)
9. https://crade.ai/guides/chatgpt-vs-claude + https://howply.com/blog/chatgpt-claude-gemini-plans-compared/ - subscription tiers (Oct 2026)
10. https://aipricecompare.org/api/glm-api-pricing.html + https://www.layer3labs.io/guides/z-ai-pricing - Z.ai corroboration (Nov 2026)
