# recompute-RESULTS.md - the receipt, priced five ways

Snapshot: savings-api-snapshot-2026-12-04.json  |  dashboard total: **$52.21** (since Oct 30 2026, 35.6 days)

## 1. Audit - the dashboard's own math reproduces to the cent

| config | model | dashboard $ | recomputed $ | delta |
|---|---|---|---|---|
| maya-minimax-maya-s.json | minimax-m3.1-flash | 0.000730 | 0.000730 | -2.50e-07 |
| maya-maya-l.json | glm-5.3-flash | 48.836239 | 48.836239 | -2.00e-08 |
| maya-ds4.json | deepseek-v4.1-flash | 2.760926 | 2.760926 | +1.90e-07 |
| maya-mm3.json | minimax-m3.1-flash | 0.058904 | 0.058904 | -2.45e-07 |
| maya-qwen-ud-iq2_xs.json | qwen3.8-flash-next | n/a ($null) | unpriced (no API) | n/a |
| maya-cyber-frost.json | cyber-frost-3.8-ps | n/a ($null) | unpriced (no API) | n/a |
| maya-glm-5.3-ud-iq2_m.json | glm-5.3 | 0.064113 | 0.064113 | +2.80e-07 |
| maya-glm-5.3-maya-xs.json | glm-5.3 | 0.478502 | 0.478502 | -5.00e-07 |
| maya-hy4-flash-maya-l.json | hy4-flash | 0.009968 | 0.009968 | -4.74e-07 |
| maya-v04-qwen-32gb.json | qwen3.8-flash-32gb | n/a ($null) | unpriced (no API) | n/a |
| maya-v04-qwen-16gb.json | qwen3.8-flash-16gb | n/a ($null) | unpriced (no API) | n/a |

## 2. The daily driver's bands, billed by everyone (glm-5.3-flash)

Bands: input 42,980,242 / cached 1,340,015,506 / output 4,377,475 / 6,237 requests

| Price card | $/1M in | $/1M cached | $/1M out | Same tokens cost | x Z.ai |
|---|---|---|---|---|---|
| Z.ai GLM-5.3-Flash (Maya's card) | 0.15 | 0.03 | 0.50 | **$48.84** | 1.00x |
| OpenAI gpt-6-luna (budget) | 0.10 | 0.01 | 0.50 | **$19.89** | 0.41x |
| OpenAI gpt-6.2-sol (mid) | 2.00 | 0.10 | 10.00 | **$263.74** | 5.40x |
| OpenAI gpt-6.2-astra (flagship, short-ctx) | 8.00 | 0.40 | 40.00 | **$1054.95** | 21.60x |
| OpenAI gpt-6.2-astra (flagship, long-ctx) | 16.00 | 0.80 | 60.00 | **$2022.34** | 41.41x |
| Claude Sonnet 4.6 | 3.00 | 0.30 | 15.00 | **$596.61** | 12.22x |
| Claude Opus 4.7 | 5.00 | 0.50 | 25.00 | **$994.35** | 20.36x |
| grok-4.7 (base rates) | 2.00 | 0.50 | 6.00 | **$782.23** | 16.02x |
| Meta Muse Wonder (closed, Oct 2026) | 4.00 | 0.20 | 20.00 | **$527.47** | 10.80x |
| Meta Muse Ember (>200K tier, see notes) | 0.30 | 0.01 | 1.50 | **$35.54** | 0.73x |
| Llama 4 Maverick hosted 1M (no cache discount) | 0.20 | 0.20 | 0.80 | **$280.10** | 5.74x |

## 3. Break-even (rig $3,100 + power $877/yr; receipt window 35.6 days)

| Price card | Displaced $/yr | Net after power | Hardware payback |
|---|---|---|---|
| Z.ai GLM-5.3-Flash (Maya's card) | $501 | $-376 | never (power exceeds displaced spend) |
| OpenAI gpt-6-luna (budget) | $204 | $-673 | never (power exceeds displaced spend) |
| OpenAI gpt-6.2-sol (mid) | $2,704 | $1,827 | 20.4 months |
| OpenAI gpt-6.2-astra (flagship, short-ctx) | $10,816 | $9,939 | 3.7 months |
| OpenAI gpt-6.2-astra (flagship, long-ctx) | $20,735 | $19,858 | 1.9 months |
| Claude Sonnet 4.6 | $6,117 | $5,240 | 7.1 months |
| Claude Opus 4.7 | $10,195 | $9,318 | 4.0 months |
| grok-4.7 (base rates) | $8,020 | $7,143 | 5.2 months |
| Meta Muse Wonder (closed, Oct 2026) | $5,408 | $4,531 | 8.2 months |
| Meta Muse Ember (>200K tier, see notes) | $364 | $-513 | never (power exceeds displaced spend) |
| Llama 4 Maverick hosted 1M (no cache discount) | $2,872 | $1,995 | 18.6 months |

## 4. Notes
- cached band at Z.ai rate = **82.3%** of the glm-5.3-flash line: cache is the bill.
- Anthropic cache-WRITE premium (1.25x) NOT charged - conservative against the rig.
- grok-4.7: avg 215K cached tokens/request trips its 200K surcharge (2x) - disclosed, not added.
- MiniMax card row unverified (card = half of current M3 list; ~$0.06 exposure); hy4-flash/Tencent not independently verified (~$0.01).
- Four local-only configs return $null: no API sells them - the meter cannot price the thing eps 3-4 were about.
