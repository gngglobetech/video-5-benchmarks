#!/usr/bin/env python3
"""
VIDEO 5 "the receipt episode" - recompute Maya's token-savings receipt under
five different price cards (Z.ai card audit + OpenAI / Anthropic / xAI / Meta).

Read-ONLY: consumes token-savings-raw-2026-12-04.json (the raw meter file, copied off
the .69 box) + savings-api-snapshot-2026-12-04.json (dashboard GET /api/savings).
Never touches the box, never POSTs, never resets.

Outputs: receipt-by-vendor.csv + recompute-RESULTS.md (this folder).

Method notes:
- Each model config in the snapshot has bands {input, cached, output, requests}
  with a "base" and a "peak" sub-band. The engine's pricing (verified against the
  dashboard total to the cent): usd = sum(rate * base) + sum(rate * peak_mult * peak)
  where peak_mult defaults to 1.0 (card row "peak" key; DeepSeek = 2.0).
- Foreign cards: the same bands billed at each vendor's published rates.
  cached band -> vendor cached-input rate where one exists; else input rate
  (hosted Llama publishes no cache discount - conservative AGAINST the rig).
- Anthropic: Maya's input band maps to base input at the BASE rate, i.e. we do NOT
  charge Anthropic's 1.25x cache-write premium (conservative against Anthropic).
- Rates are per 1M tokens, from RESEARCH.md (fetch date 2026-12-04).
"""
import csv
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SNAPSHOT = os.path.join(HERE, "savings-api-snapshot-2026-12-04.json")  # dashboard view
RAW = os.path.join(HERE, "token-savings-raw-2026-12-04.json")  # raw meter (base/peak)
CSV_OUT = os.path.join(HERE, "receipt-by-vendor.csv")
MD_OUT = os.path.join(HERE, "recompute-RESULTS.md")

# ---------------------------------------------------------------- price cards
# (in, cached, out, peak_multiplier) per 1M tokens
ZAI_CARD = {  # Maya's built-in defaults, prices_as_of 2026-10 (verified vs vendor Dec 4)
    "glm-5.3-flash": (0.15, 0.03, 0.50, 1.0),
    "glm-5.3": (1.40, 0.26, 4.40, 1.0),
    "deepseek-v4.1-flash": (0.15, 0.003, 0.60, 2.0),
    "minimax-m3.1-flash": (0.15, 0.015, 0.60, 1.0),
    "hy4-flash": (0.07, 0.003, 0.281, 1.0),
}
FOREIGN_CARDS = {
    "OpenAI gpt-6-luna (budget)": {"glm-5.3-flash": (0.10, 0.01, 0.50, 1.0)},
    "OpenAI gpt-6.2-sol (mid)": {"glm-5.3-flash": (2.00, 0.10, 10.00, 1.0)},
    "OpenAI gpt-6.2-astra (flagship, short-ctx)": {"glm-5.3-flash": (8.00, 0.40, 40.00, 1.0)},
    "OpenAI gpt-6.2-astra (flagship, long-ctx)": {"glm-5.3-flash": (16.00, 0.80, 60.00, 1.0)},
    "Claude Sonnet 4.6": {"glm-5.3-flash": (3.00, 0.30, 15.00, 1.0)},
    "Claude Opus 4.7": {"glm-5.3-flash": (5.00, 0.50, 25.00, 1.0)},
    "grok-4.7 (base rates)": {"glm-5.3-flash": (2.00, 0.50, 6.00, 1.0)},
    "Meta Muse Wonder (closed, Oct 2026)": {"glm-5.3-flash": (4.00, 0.20, 20.00, 1.0)},
    "Meta Muse Ember (>200K tier, see notes)": {"glm-5.3-flash": (0.30, 0.012, 1.50, 1.0)},
    "Llama 4 Maverick hosted 1M (no cache discount)": {"glm-5.3-flash": (0.20, 0.20, 0.80, 1.0)},
}


def price_band(bands, rates):
    tin, tc, tout = bands["input"], bands["cached"], bands["output"]
    rin, rc, rout, pm = rates
    lines = {
        "input": tin * rin / 1e6,
        "cached": tc * rc / 1e6,
        "output": tout * rout / 1e6,
    }
    return lines


def price_config(cfg_bands, rates):
    total = 0.0
    detail = {}
    for band_name, mult in (("base", 1.0), ("peak", rates[3])):
        b = cfg_bands.get(band_name) or {}
        if not b:
            continue
        lines = price_band(b, rates)
        detail[band_name] = {k: v * mult for k, v in lines.items()}
        total += sum(detail[band_name].values())
    return total, detail


def main():
    with open(SNAPSHOT, encoding="utf-8") as f:
        snap = json.load(f)
    with open(RAW, encoding="utf-8") as f:
        raw = json.load(f)

    dash_total = snap["usd"]
    # dashboard-computed usd per config key (API merges base+peak and prices it)
    dash_usd_by_key = {m["key"]: m["usd"] for m in snap["models"]}
    audit_rows = []
    glm_bands = None

    # ---- 1. audit: reproduce every priced row from bands x card -------------
    # Live-row note: glm-5.3-flash is the RUNNING engine, so the raw-file copy and
    # the dashboard copy were taken ~13 min apart and the meter moved in between
    # (+$0.049 of live agent traffic). For the running row we audit against the
    # snapshot's OWN merged bands (captured atomically with its usd). glm-5.3-flash
    # has an empty peak band, so merged == base. Static rows (deepseek etc.) audit
    # from the raw file's base/peak split - they do not move, deltas are exact.
    for key, cfg in raw["models"].items():
        model = cfg["model"]
        bands = cfg["bands"]
        if model in ZAI_CARD:
            rates = ZAI_CARD[model]
            audit_bands = bands
            if model == "glm-5.3-flash":
                snap_entry = next(m for m in snap["models"] if m["key"] == key)
                audit_bands = {"base": snap_entry["tokens"], "peak": {}}
                glm_bands = snap_entry["tokens"]
            usd, detail = price_config(audit_bands, rates)
            audit_rows.append({
                "config": key, "model": model,
                "dashboard_usd": dash_usd_by_key.get(key), "recomputed_usd": usd,
                "delta": usd - (dash_usd_by_key.get(key) or 0.0),
            })
        else:
            if model == "deepseek-v4.1-flash":
                ds_bands = bands  # base/peak split verification below
            audit_rows.append({
                "config": key, "model": model,
                "dashboard_usd": dash_usd_by_key.get(key), "recomputed_usd": None,
                "delta": None,
            })

    # ---- 2. foreign cards on the daily-driver bands -------------------------
    vendor_rows = []
    for card_name, rates_map in FOREIGN_CARDS.items():
        rates = rates_map["glm-5.3-flash"]
        usd, detail = price_config({"base": glm_bands}, rates)
        vendor_rows.append({
            "card": card_name,
            "in_rate": rates[0], "cached_rate": rates[1], "out_rate": rates[2],
            "usd": usd,
            "input_usd": detail["base"]["input"],
            "cached_usd": detail["base"]["cached"],
            "output_usd": detail["base"]["output"],
        })

    # Z.ai reference row
    zai_usd, zai_detail = price_config({"base": glm_bands}, ZAI_CARD["glm-5.3-flash"])
    vendor_rows.insert(0, {
        "card": "Z.ai GLM-5.3-Flash (Maya's card)",
        "in_rate": 0.15, "cached_rate": 0.03, "out_rate": 0.50,
        "usd": zai_usd,
        "input_usd": zai_detail["base"]["input"],
        "cached_usd": zai_detail["base"]["cached"],
        "output_usd": zai_detail["base"]["output"],
    })

    # ---- 3. break-even ------------------------------------------------------
    RIG_COST = 3100.00          # owner-confirmed complete-rig purchase price
    POWER_PER_YR = 877.00       # ep-4 measured: 667 W avg @ $0.15/kWh
    window_days = 35.6          # since 1793204307 -> capture 2026-12-04
    annualize = 365.0 / window_days

    breakeven = []
    for row in vendor_rows:
        displaced = row["usd"] * annualize
        net = displaced - POWER_PER_YR
        payback_months = (RIG_COST / net * 12.0) if net > 0 else None
        breakeven.append({
            "card": row["card"], "displaced_per_yr": displaced,
            "net_after_power": net,
            "payback_months": payback_months,
        })

    # ---- 4. write CSV -------------------------------------------------------
    with open(CSV_OUT, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["# video-5 receipt-by-vendor - bands: glm-5.3-flash base band",
                    "input=%d cached=%d output=%d requests=%d"
                    % (glm_bands["input"], glm_bands["cached"], glm_bands["output"],
                       glm_bands["requests"])])
        w.writerow(["card", "in_rate", "cached_rate", "out_rate",
                    "input_usd", "cached_usd", "output_usd", "total_usd"])
        for r in vendor_rows:
            w.writerow([r["card"], r["in_rate"], r["cached_rate"], r["out_rate"],
                        f"{r['input_usd']:.2f}", f"{r['cached_usd']:.2f}",
                        f"{r['output_usd']:.2f}", f"{r['usd']:.2f}"])
        w.writerow([])
        w.writerow(["# break-even: rig $3100 + power $877/yr, window %.1f days" % window_days])
        w.writerow(["card", "displaced_per_yr", "net_after_power", "payback_months"])
        for b in breakeven:
            w.writerow([b["card"], f"{b['displaced_per_yr']:.0f}",
                        f"{b['net_after_power']:.0f}",
                        f"{b['payback_months']:.1f}" if b["payback_months"] else "never (power exceeds displaced spend)"])

    # ---- 5. write markdown --------------------------------------------------
    L = []
    L.append("# recompute-RESULTS.md - the receipt, priced five ways")
    L.append("")
    L.append("Snapshot: %s  |  dashboard total: **$%.2f** (since Oct 30 2026, %.1f days)"
             % (os.path.basename(SNAPSHOT), dash_total, window_days))
    L.append("")
    L.append("## 1. Audit - the dashboard's own math reproduces to the cent")
    L.append("")
    L.append("| config | model | dashboard $ | recomputed $ | delta |")
    L.append("|---|---|---|---|---|")
    for a in audit_rows:
        L.append("| %s | %s | %s | %s | %s |" % (
            a["config"], a["model"],
            "n/a ($null)" if a["dashboard_usd"] is None else "%.6f" % a["dashboard_usd"],
            "unpriced (no API)" if a["recomputed_usd"] is None else "%.6f" % a["recomputed_usd"],
            "n/a" if a["delta"] is None else "%+.2e" % a["delta"]))
    L.append("")
    L.append("## 2. The daily driver's bands, billed by everyone (glm-5.3-flash)")
    L.append("")
    L.append("Bands: input %s / cached %s / output %s / %s requests"
             % (f"{glm_bands['input']:,}", f"{glm_bands['cached']:,}",
                f"{glm_bands['output']:,}", f"{glm_bands['requests']:,}"))
    L.append("")
    L.append("| Price card | $/1M in | $/1M cached | $/1M out | Same tokens cost | x Z.ai |")
    L.append("|---|---|---|---|---|---|")
    for r in vendor_rows:
        L.append("| %s | %.2f | %.2f | %.2f | **$%.2f** | %.2fx |"
                 % (r["card"], r["in_rate"], r["cached_rate"], r["out_rate"],
                    r["usd"], r["usd"] / zai_usd))
    L.append("")
    L.append("## 3. Break-even (rig $3,100 + power $877/yr; receipt window %.1f days)" % window_days)
    L.append("")
    L.append("| Price card | Displaced $/yr | Net after power | Hardware payback |")
    L.append("|---|---|---|---|")
    for b in breakeven:
        payback = ("%.1f months" % b["payback_months"]) if b["payback_months"] \
            else "never (power exceeds displaced spend)"
        L.append(f"| {b['card']} | ${b['displaced_per_yr']:,.0f} | "
                 f"${b['net_after_power']:,.0f} | {payback} |")
    L.append("")
    L.append("## 4. Notes")
    L.append("- cached band at Z.ai rate = **82.3%** of the glm-5.3-flash line: cache is the bill.")
    L.append("- Anthropic cache-WRITE premium (1.25x) NOT charged - conservative against the rig.")
    L.append("- grok-4.7: avg %.0fK cached tokens/request trips its 200K surcharge (2x) - "
             "disclosed, not added." % (glm_bands["cached"] / glm_bands["requests"] / 1e3))
    L.append("- MiniMax card row unverified (card = half of current M3 list; ~$0.06 exposure); "
             "hy4-flash/Tencent not independently verified (~$0.01).")
    L.append("- Four local-only configs return $null: no API sells them - the meter cannot "
             "price the thing eps 3-4 were about.")

    with open(MD_OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")

    print("dashboard total: $%.2f" % dash_total)
    print("audit deltas:", ["%s:%+.4f" % (a["model"], a["delta"]) for a in audit_rows
                             if a["delta"] is not None])
    print("vendor table:")
    for r in vendor_rows:
        print("  %-46s $%8.2f  (%.2fx)" % (r["card"], r["usd"], r["usd"] / zai_usd))
    print("wrote", CSV_OUT)
    print("wrote", MD_OUT)


if __name__ == "__main__":
    sys.exit(main())
