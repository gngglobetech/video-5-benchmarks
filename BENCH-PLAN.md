# VIDEO 5 (series finale candidate) - Bench plan: "the receipt episode"

**Working title (locked, title first):** My AI Server Saved Me $52. Claude Would Charge $597.

**The question the owner asked:** Maya's dashboard (#monitor) shows "$51.99 saved".
What does that number actually mean against paid AI - OpenAI, Claude, Grok, Meta?

**The one-sentence answer this episode earns:** $52.21 is the receipt for 5.5 weeks of
heavy agent work priced at Z.ai's published rates - the cheapest credible rate card in
the market. The SAME token bands billed at the other majors' published rates come to
$264-$1,055. The number is real, the frame is the interesting part, and owning the rig
means you choose the frame.

## What the meter actually counts (read-only, verified 2026-12-04)

- Maya tracks per-config token BANDS in `~/project-maya/token-savings.json` (server-local path):
  `input` (cache misses), `cached` (prompt-cache hits), `output`, `requests` - cumulative
  since ~Oct 30 2026 (`since` 1793204307).
- The dashboard applies a PRICE CARD (`/api/savings` shows it: `prices_as_of: 2026-10`,
  every row `custom: false` - these are Maya's built-in defaults, owner never edited them):
  - glm-5.3-flash (Z.ai): $0.15 in / $0.03 cached / $0.50 out per 1M
  - glm-5.3 (Z.ai): $1.40 / $0.26 / $4.40
  - deepseek-v4.1-flash (DeepSeek): $0.15 / $0.003 / $0.60, `peak: 2.0`
  - minimax-m3.1-flash (MiniMax): $0.15 / $0.015 / $0.60
  - hy4-flash (Tencent): $0.07 / $0.003 / $0.281
  - qwen3.8-flash-next, cyber-frost, qwen-32gb, qwen-16gb: **no card row - `$null`**.
    No API sells them. The calculator cannot price local-only models. (That is the point.)
- DANGER: `/api/savings/reset` WIPES the counter. Everything in this plan is GET-only.
  No POST, no PUT, no writes to token-savings.json, no model swaps, no restarts.

## The receipt (captured 2026-12-04 ~15:00, savings-api-snapshot-2026-12-04.json)

- Total: **$52.21** since Oct 30 (kickoff said $51.99 same morning - the meter moved
  $0.22 while we started production; the counter does not stop. Story beat, use it).
- glm-5.3-flash (Maya-L, daily driver): 42,980,242 input / 1,340,015,506 cached /
  4,377,475 output / 6,237 requests = **$48.84** of the total. **82% of the bill is
  cache reads** (1.34B hits at Z.ai's $0.03 rate).
- deepseek-v4.1-flash: 1.58M / 254.9M / 1.85M / 1,171 req = $2.76 (incl. peak band).
- All other priced rows: $0.61 combined. Four unpriced rows: `$null`.
- Current engine session ("start"): $4.18 in ~17 h - the agent is the biggest customer.
- Per-client telemetry (usage.days): the opencode agent burned 130.1M input tokens
  Dec 3-4, 98.7% of them cache hits. The AI that makes the channel is the workload.

## Method 1 - audit the auditor (deterministic recompute, tracked script)

`recompute-receipt.py` (this folder) reads the captured snapshot and:

1. Reproduces every priced row to the cent from bands x card (proves we understand the
   meter - no trusting the dashboard). DeepSeek peak band = 2.0x multiplier on all rates;
   verified against DeepSeek's published peak=2x-off-peak table.
2. Recomputes the SAME bands under four foreign price cards (Nov-Dec 2026 published
   rates, RESEARCH.md for sources):

| Vendor | Model (the comp) | in / cached / out per 1M | Same bands cost |
|---|---|---|---|
| Z.ai (Maya's card) | GLM-5.3-Flash | 0.15 / 0.03 / 0.50 | **$48.84** |
| OpenAI (budget) | gpt-6-luna | 0.10 / 0.01 / 0.50 | **$19.89** - the honest exception |
| OpenAI (mid) | gpt-6.2-sol | 2.00 / 0.10 / 10.00 | **$263.74** |
| Meta (hosted) | Llama 4 Maverick 1M | 0.20 / (none) / 0.80 | **$280.10** (no cache discount) |
| Anthropic (mid) | Claude Sonnet 4.6 | 3.00 / 0.30 / 15.00 | **$596.60** |
| xAI | grok-4.7 | 2.00 / 0.50 / 6.00 | **$782.24** (+2x past 200K ctx) |
| Anthropic (flagship) | Claude Opus 4.7 | 5.00 / 0.50 / 25.00 | **$994.35** |
| OpenAI (flagship) | gpt-6.2-astra | 8.00 / 0.40 / 40.00 | **$1,054.95** (short-ctx; 2x long-ctx) |

3. Emits CSV + a markdown table for the repo, plus a break-even section:

## Method 2 - break-even (the owner's $3,100 number, NOT the sold-median estimate)

- Cost basis: **$3,100** complete rig (owner-confirmed purchase price, Dec 4 2026).
  Today's sold-median value of the cards alone ~$4,170 (ep-4 RESEARCH.md) - appreciation
  beat, "bought at the bottom of the cliff", use but never add to savings.
- Power: **$877/yr** (ep-4 measured: 667 W avg across 8 GPUs @ $0.15/kWh, stated not measured).
- Displaced spend: $52.21 / 36.5 days -> ~$530/yr at the Z.ai card. Vs Claude Sonnet
  rates ~$5,970/yr. Vs astra ~$10,550/yr. The rig LOSES to the power bill against Z.ai
  rates and prints money against everyone else's. Narrate both. That is the honest receipt.

## Method 3 - the subscription counterfactual (research, [SOURCE])

$20/mo ChatGPT Plus / $20 Claude Pro would be ~$24 over the same 36.5 days - nominally
cheaper than the Z.ai receipt. What it cannot do: serve an OpenAI-compatible endpoint to
an autonomous agent, 6,237 requests with a 1M-context cache, model swapping, data that
never leaves the house, or run models no API sells. Verdict phrasing: "if your workload
fits in a $20 chat window, buy the subscription. This workload does not."

## Honesty breaks (narrate, do not hide)

- The meter's counterfactual is API metering, not subscriptions - different product.
- gpt-6-luna prices BELOW the rig's card for this workload. The rig's win is not
  "cheapest tokens in the world"; it is frontier-class context/cache/agency on owned
  hardware with zero per-token rent. Say the cheap row out loud.
- MiniMax card row unverified at half the current M3 list (~6 cents exposure);
  hy4-flash/Tencent not independently verified (1 cent). Stated on screen.
- Bands count tokens the engine saw, not what a vendor WOULD have metered (different
  tokenizers, different cache behaviors, Anthropic also charges cache WRITES which the
  bands cannot express - our mapping is conservative: input band at base rate).
- Grok's 2x surcharge past 200K request context would likely roughly double its number
  (avg 215K cached tokens/request) - noted, not added.
- The price card is Oct-2026 vintage and the vendor pages moved around it (MiniMax);
  re-audit date-stamped on every [SOURCE].

## Deliverables

- `savings-api-snapshot-2026-12-04.json` (raw capture, done)
- `recompute-receipt.py` + `receipt-by-vendor.csv` + `recompute-RESULTS.md`
- `RESEARCH.md` (every rate with URL + fetch date)
- 06-benchmarks/video-05-publish/ (sanitized) -> repo `video-5-benchmarks`
- Then: title/thumbnail (locked above; 3 concepts), full script (8 chapters + the Gap
  ep.5 finale callbacks), b-roll, voice, render, **AGENTS.md step-8 yt-dossier QC HARD
  GATE**, review gate. NO UPLOAD.

## Rules (unchanged from ep-4)

- Temperature-zero-grade discipline: every number in the script is [MEASURE] (this
  folder) or [SOURCE] (RESEARCH.md line). Nothing rounded into a better story.
- The luna row, the power loss at Z.ai rates, and the $null rows get narrated.
- Read-only on the .69 box forever in this episode. No /api/savings/reset, no swaps.
