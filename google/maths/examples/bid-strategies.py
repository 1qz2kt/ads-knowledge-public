#!/usr/bin/env python3
"""Worked examples for google/maths/bid-strategies.md (roadmap card G-05). Python 3.9+, standard library only.

  python3 -I google/maths/examples/bid-strategies.py                  print every example block (what the page must contain)
  python3 -I google/maths/examples/bid-strategies.py --check [page]   exit 1 if a block in the page differs from the script
  python3 -I google/maths/examples/bid-strategies.py --write [page]   rewrite the blocks in the page from the script

[page] is the path of a copy of the page to read (the mutation test passes a doctored copy); it defaults to the real page.

The page holds one block per example, between "<!-- example:ID -->" and "<!-- /example:ID -->", and the block is exactly
what this script prints for ID, so no number in a worked example is typed by hand.

Inputs. Google's own figures are used where a Google page gives them (the $0.25 and 23 clicks of the Manual CPC page, the
$10 target and +40% device adjustment of the Target CPA page, the 500% of the Target ROAS page, the $1 by 3 nights by +20%
of the hotel page, the $10 target and $5 actual CPA of the August 2026 change page). The module's own A and B click types
are reused from 04 section 2.2. Everything else, above all the eight toy auctions, is "illustrative input, not a benchmark".

Model (our reasoning, built on Aggarwal, Badanidiyuru and Mehta, WINE 2019): for each auction j the bidder knows, in
hindsight, the price p it would pay if it won and the expected value v it would get. With a bid proportional to value,
b = k * v, it wins exactly the auctions with p / v <= k. Every strategy below is a choice of which auctions to win, so
each is a rule for picking k. Wins are taken whole, in order of value per dollar; the theory's linear-programme optimum
may split the last auction, which is a difference of at most a few auctions (WINE 2019, Theorem 1).
"""
import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

PAGE = Path(__file__).resolve().parent.parent / "bid-strategies.md"


# ---------------------------------------------------------------- formatting
def rnd(x, nd):
    return Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-nd), rounding=ROUND_HALF_UP)


def f(x, nd=2):
    return f"{rnd(x, nd):,.{nd}f}"


def pct(x, nd=0):
    return f(100 * x, nd) + "%"


def usd(x, nd=2):
    return "$" + f(x, nd)


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    out += ["| " + " | ".join(str(c) for c in row) + " |" for row in rows]
    return "\n".join(out)


# ---------------------------------------------------------------- the eight toy auctions (illustrative input, not a benchmark)
# name, chance a click converts (v), price to win one click (p, in dollars), value of one conversion (w, in dollars)
AUCTIONS = [
    ("A", 0.10, 1.00, 20),
    ("B", 0.08, 1.20, 20),
    ("C", 0.05, 1.00, 150),
    ("D", 0.04, 1.50, 20),
    ("E", 0.03, 1.20, 200),
    ("F", 0.02, 1.00, 20),
    ("G", 0.02, 1.50, 90),
    ("H", 0.01, 1.00, 20),
]
BUDGET_SMALL, BUDGET_LARGE = 5.00, 9.00        # illustrative budgets for the week's toy auctions, in dollars
TARGET_CPA = 20.00                             # illustrative target CPA, dollars per conversion
TARGET_ROAS = 3.00                             # illustrative target ROAS as a ratio (300%)


def cpa_of(a):
    return a[2] / a[1]                         # price / chance = cost per conversion if this auction is won


def val_of(a):
    return a[1] * a[3]                         # expected conversion value of one click


def roas_of(a):
    return val_of(a) / a[2]                    # expected value per dollar if won


BY_CONV = sorted(AUCTIONS, key=lambda a: cpa_of(a))               # best conversions per dollar first
BY_VALUE = sorted(AUCTIONS, key=lambda a: -roas_of(a))            # best value per dollar first
BY_CLICK = sorted(AUCTIONS, key=lambda a: a[2])                   # cheapest click first (stable on ties)


def totals(won):
    cost = sum(a[2] for a in won)
    conv = sum(a[1] for a in won)
    value = sum(val_of(a) for a in won)
    return len(won), cost, conv, value


def within_budget(order, budget):
    won, spent = [], 0.0
    for a in order:
        if spent + a[2] > budget + 1e-9:
            break
        won.append(a)
        spent += a[2]
    return won


def names(won):
    return ", ".join(a[0] for a in won)


def summary_row(label, won):
    n, cost, conv, value = totals(won)
    return [label, names(won), n, usd(cost), f(conv, 2), usd(value), usd(cost / conv), f(value / cost, 2)]


SUMMARY_HEAD = ["Strategy", "Auctions won", "Clicks", "Spend", "Conversions", "Conversion value", "Cost per conversion", "Value per $ spent"]


# ---------------------------------------------------------------- 1. two click types, three objectives
CLICK_A = (0.02, 100)     # 04 section 2.2: 2% chance of a $100 sale
CLICK_B = (0.05, 20)      # 04 section 2.2: 5% chance of a $20 sale


def ex_click_types():
    va, vb = CLICK_A[0] * CLICK_A[1], CLICK_B[0] * CLICK_B[1]
    rows = [["A", pct(CLICK_A[0]), usd(CLICK_A[1], 0), usd(va)], ["B", pct(CLICK_B[0]), usd(CLICK_B[1], 0), usd(vb)]]
    return "\n".join([
        "Inputs: the two click types of module 04 section 2.2 (illustrative input, not a benchmark).", "",
        table(["Click type", "Chance a click converts", "Value of a conversion", "Expected value per click"], rows), "",
        f"- Maximize conversions counts conversions, so B ranks first ({pct(CLICK_B[0])} against {pct(CLICK_A[0])} chance).",
        f"- Maximize conversion value counts value, so A ranks first ({usd(va)} against {usd(vb)} per click).",
        "- Maximize clicks gives both click types a value of 1, so neither ranks first on this basis; only the price of the click separates them.",
    ])


# ---------------------------------------------------------------- 2. the eight auctions
def ex_auctions():
    rows = [[a[0], f(a[1], 2), usd(a[2]), usd(a[3], 0), usd(cpa_of(a)), f(roas_of(a), 2)] for a in AUCTIONS]
    return "\n".join([
        "Inputs: eight auctions, each with a chance that a click converts, the price to win one click and the value of a conversion (illustrative input, not a benchmark). The last two columns are computed: price ÷ chance, and chance × value ÷ price.", "",
        table(["Auction", "Chance a click converts", "Price to win a click", "Value of a conversion", "Cost per conversion if won", "Value per $ if won"], rows), "",
        "- A bid of k times the chance of converting wins an auction when k × chance is at least the price, which is the same as k being at least the cost per conversion in the fifth column.",
    ])


# ---------------------------------------------------------------- 3. budget only: three strategies, one budget
def ex_budget_only():
    rows = [
        summary_row("Maximize clicks", within_budget(BY_CLICK, BUDGET_SMALL)),
        summary_row("Maximize conversions", within_budget(BY_CONV, BUDGET_SMALL)),
        summary_row("Maximize conversion value", within_budget(BY_VALUE, BUDGET_SMALL)),
    ]
    return "\n".join([
        f"Inputs: the eight auctions above and a budget of {usd(BUDGET_SMALL, 0)} for the period (illustrative input, not a benchmark). Each strategy takes auctions in the order of its own measure (cheapest click, lowest cost per conversion, highest value per dollar) and stops when the next one does not fit.", "",
        table(SUMMARY_HEAD, rows), "",
        "- The same budget buys the same number of clicks under all three, yet different conversions and value: the objective decides which clicks are bought, and the budget only says when to stop.",
    ])


# ---------------------------------------------------------------- 4. Target CPA
def prefix_under_cpa(order, target):
    won = []
    for a in order:
        n, cost, conv, _ = totals(won + [a])
        if cost / conv > target + 1e-9:
            break
        won.append(a)
    return won


def ex_tcpa():
    won = prefix_under_cpa(BY_CONV, TARGET_CPA)
    rows, acc = [], []
    for a in BY_CONV:
        acc.append(a)
        n, cost, conv, _ = totals(acc)
        rows.append([a[0], usd(cpa_of(a)), usd(cost), f(conv, 2), usd(cost / conv), "yes" if a in won else "no"])
    last, nxt = won[-1], BY_CONV[len(won)]
    k_lo, k_hi = cpa_of(last), cpa_of(nxt)
    simple = [a for a in BY_CONV if cpa_of(a) <= TARGET_CPA + 1e-9]
    s_n, s_cost, s_conv, _ = totals(simple)
    n, cost, conv, _ = totals(won)
    big = within_budget(BY_CONV, BUDGET_LARGE)
    bn, bcost, bconv, _ = totals(big)
    capped = within_budget(won, BUDGET_SMALL)
    cn, ccost, cconv, _ = totals(capped)
    return "\n".join([
        f"Inputs: the eight auctions and a target CPA of {usd(TARGET_CPA, 0)} (illustrative input, not a benchmark). Auctions are added in order of cost per conversion while the running average cost per conversion stays within the target.", "",
        table(["Auction added", "Its own cost per conversion", "Spend so far", "Conversions so far", "Average cost per conversion", f"Average within {usd(TARGET_CPA, 0)}?"], rows), "",
        f"- Result: {names(won)} are won, for {usd(cost)} and {f(conv, 2)} conversions, an average of {usd(cost / conv)}. The last auction won ({last[0]}) costs {usd(k_lo)} per conversion on its own, {f(k_lo / TARGET_CPA, 2)} times the target.",
        f"- To win through {last[0]} and lose {nxt[0]}, the bid multiplier k must be at least {usd(k_lo)} and below {usd(k_hi)} per unit of conversion chance, which is {f(k_lo / TARGET_CPA, 2)} to {f(k_hi / TARGET_CPA, 2)} times the target.",
        f"- The shortcut \"bid = target × chance of converting\" is k = {usd(TARGET_CPA, 0)}. It wins only {names(simple)}: {usd(s_cost)} for {f(s_conv, 2)} conversions, an average of {usd(s_cost / s_conv)}, which leaves the target's room unused.",
        f"- Compare Maximize conversions on a budget of {usd(BUDGET_LARGE, 0)} (illustrative input, not a benchmark): it wins {names(big)} for {usd(bcost)} and {f(bconv, 2)} conversions, an average of {usd(bcost / bconv)}. Against the target run it buys {f(bconv - conv, 2)} more conversions for {usd(bcost - cost)} more, which is {usd((bcost - cost) / (bconv - conv))} per added conversion.",
        f"- Add a budget of {usd(BUDGET_SMALL, 0)} (illustrative input, not a benchmark) to the {usd(TARGET_CPA, 0)} target: the budget stops the run after {capped[-1][0]}, at {usd(ccost)} for {f(cconv, 2)} conversions, an average of {usd(ccost / cconv)}. The budget binds first, and the target's room goes unused.",
    ])


# ---------------------------------------------------------------- 5. Target ROAS
def prefix_over_roas(order, target):
    won = []
    for a in order:
        _, cost, _, value = totals(won + [a])
        if value / cost < target - 1e-9:
            break
        won.append(a)
    return won


def ex_troas():
    won = prefix_over_roas(BY_VALUE, TARGET_ROAS)
    rows, acc = [], []
    for a in BY_VALUE:
        acc.append(a)
        _, cost, _, value = totals(acc)
        rows.append([a[0], f(roas_of(a), 2), usd(cost), usd(value), f(value / cost, 2), "yes" if a in won else "no"])
    last, nxt = won[-1], BY_VALUE[len(won)]
    k_lo, k_hi = 1 / roas_of(last), 1 / roas_of(nxt)
    simple = [a for a in BY_VALUE if roas_of(a) >= TARGET_ROAS - 1e-9]
    _, s_cost, _, s_value = totals(simple)
    _, cost, _, value = totals(won)
    google_pct = 5 / 1 * 100
    mod_value, mod_target = 60, 4.0
    return "\n".join([
        f"Inputs: the eight auctions and a target ROAS of {pct(TARGET_ROAS)}, which is the ratio {f(TARGET_ROAS, 1)} (illustrative input, not a benchmark). Auctions are added in order of expected value per dollar while the running value per dollar stays at or above the target. Google's own example for the percentage form is $5 of sales for each $1 of spend, {f(google_pct, 0)}%.", "",
        table(["Auction added", "Its own value per $", "Spend so far", "Expected value so far", "Value per $ so far", f"At or above {f(TARGET_ROAS, 1)}?"], rows), "",
        f"- Result: {names(won)} are won, for {usd(cost)} of spend and {usd(value)} of expected value, {f(value / cost, 2)} per dollar. The last auction won ({last[0]}) returns only {f(roas_of(last), 2)} per dollar on its own, below the target of {f(TARGET_ROAS, 1)}.",
        f"- With a bid of k times the expected value of the click, winning through {last[0]} and losing {nxt[0]} needs k at least {f(k_lo, 4)} and below {f(k_hi, 4)}; the shortcut \"bid = value ÷ target\" is k = {f(1 / TARGET_ROAS, 4)}.",
        f"- The shortcut wins only {names(simple)}: {usd(s_cost)} of spend for {usd(s_value)} of expected value, so it also leaves the target's room unused.",
        f"- The module's shortcut example (its own illustrative input, not a benchmark): a click expected to bring {usd(mod_value, 0)} under a {pct(mod_target)} target gives {usd(mod_value / mod_target)}, and one expected to bring {usd(10, 0)} gives {usd(10 / mod_target)}; when only the target limits spending, the bid in the theory's formula is not below these.",
    ])


# ---------------------------------------------------------------- 6. device adjustment on a target (Google's example)
def ex_device_target():
    base, adj = 10, 0.40
    return "\n".join([
        "Inputs: Google's own example on the Target CPA page, a target CPA of $10 and a +40% mobile bid adjustment.", "",
        f"- Under Target CPA the adjustment changes the target, not the bid: {usd(base, 0)} × (1 + {pct(adj)}) = {usd(base * (1 + adj), 0)} on mobile.",
        "- Google adds that a -100% mobile adjustment prevents the ads showing on mobile devices.",
    ])


# ---------------------------------------------------------------- 7. Target impression share
PRICES = [0.20, 0.35, 0.50, 0.60, 0.80, 1.00, 1.20, 1.50, 2.00, 3.50]   # illustrative price needed to win each of ten auctions
SHARES = [0.50, 0.65, 0.80, 1.00]
CPC_LIMIT = 1.00


def ex_impression_share():
    n = len(PRICES)
    rows = []
    prev_cost, prev_wins = 0.0, 0
    for s in SHARES:
        wins = -(-int(round(s * n * 1000)) // 1000)     # round up to a whole auction
        cost = sum(PRICES[:wins])
        add = f"{usd((cost - prev_cost) / (wins - prev_wins))}" if wins > prev_wins else "-"
        rows.append([pct(s), wins, usd(PRICES[wins - 1]), usd(cost), usd(cost / wins), add, "yes" if PRICES[wins - 1] <= CPC_LIMIT + 1e-9 else "no"])
        prev_cost, prev_wins = cost, wins
    reach = sum(1 for p in PRICES if p <= CPC_LIMIT + 1e-9)
    return "\n".join([
        f"Inputs: ten auctions in which the price needed to win is {', '.join(usd(p) for p in PRICES)} (illustrative input, not a benchmark), and a cap on the bid of {usd(CPC_LIMIT)}. To show in a share s of the auctions the bid must reach the price of the auction at that rank; the spend assumes each won auction costs its own price, which is our simplification and not a stated Google rule.", "",
        table(["Target share", "Auctions to win", "Bid needed", "Spend", "Average price per win", "Average price of the wins added since the row above", "Reachable under the cap?"], rows), "",
        f"- With the cap at {usd(CPC_LIMIT)} the highest share reachable is {reach} of {n}, {pct(reach / n)}, so a target above that cannot be met, as Google warns for a bid limit set too low.",
        "- The price of each extra share point rises as the share nears 100%, because the last auctions are the dearest.",
    ])


# ---------------------------------------------------------------- 8. Manual CPC and Enhanced CPC
def ex_manual_cpc():
    clicks, bid = 23, 0.25
    rate, per_conv = 0.02, 50
    value_click = rate * per_conv
    price = 0.60
    nights, base, adj = 3, 1.00, 0.20
    return "\n".join([
        "Inputs: Google's Manual CPC example (23 clicks at a $0.25 max. CPC) and its hotel example ($1 per night, 3 nights, +20% desktop); the conversion rate and value per conversion are illustrative input, not a benchmark.", "",
        f"- The most 23 clicks can cost at a {usd(bid)} max. CPC is {clicks} × {usd(bid)} = {usd(clicks * bid)}. The actual cost is usually lower, because you pay only what is needed to clear the Ad Rank thresholds and beat the next advertiser.",
        f"- A click worth {usd(value_click)} (a {pct(rate)} chance of a conversion worth {usd(per_conv, 0)}) breaks even at a max. CPC of {usd(value_click)}; at a price of {usd(price)} per click the expected gain is {usd(value_click - price)} per click. This is the theory's utility-maximizer with no budget limit, which bids its value.",
        f"- Hotel Enhanced CPC: {usd(base)} × {nights} nights = {usd(base * nights)}, then × (1 + {pct(adj)}) = {usd(base * nights * (1 + adj))} as the effective max. CPC; the page says the actual cost is less than or equal to it.",
    ])


# ---------------------------------------------------------------- 9. bid simulator on the toy week
SIM_K = [10, 20, 40, 60, 80, 100]
SIM_T = [15, 20, 25, 30]


def won_at_k(k):
    return [a for a in BY_CONV if cpa_of(a) <= k + 1e-9]


def ex_bid_simulator():
    rows, prev = [], None
    for k in SIM_K:
        won = won_at_k(k)
        n, cost, conv, _ = totals(won)
        if prev is None:
            add_cost, add_conv, marg = usd(cost), f(conv, 2), usd(cost / conv)
        else:
            dc, dv = cost - prev[0], conv - prev[1]
            add_cost, add_conv, marg = usd(dc), f(dv, 2), (usd(dc / dv) if dv > 1e-12 else "-")
        rows.append([f"{k}", n, usd(cost), f(conv, 2), usd(cost / conv), add_cost, add_conv, marg])
        prev = (cost, conv)
    return "\n".join([
        "Inputs: the eight auctions, replayed at six bid multipliers k (dollars per unit of conversion chance; illustrative input, not a benchmark). This is a toy of what a bid simulator reports: what the same period would have produced at a different bid.", "",
        table(["k", "Clicks", "Spend", "Conversions", "Average cost per conversion", "Added spend", "Added conversions", "Cost per added conversion"], rows), "",
        "- The average cost per conversion moves slowly while the cost of each added conversion climbs fast; a row's average hides what the last step cost.",
    ])


def ex_target_simulator():
    rows = []
    for t in SIM_T:
        won = prefix_under_cpa(BY_CONV, t)
        n, cost, conv, _ = totals(won)
        rows.append([usd(t, 0), n, names(won), usd(cost), f(conv, 2), usd(cost / conv), usd(cpa_of(won[-1]))])
    return "\n".join([
        "Inputs: the same eight auctions replayed under four target CPAs (illustrative input, not a benchmark). This is a toy of what a target simulator reports.", "",
        table(["Target CPA", "Clicks", "Auctions won", "Spend", "Conversions", "Average cost per conversion", "Cost per conversion of the last auction won"], rows), "",
        "- A looser target buys more conversions, and the average stays below the target while the last auctions won cost far more than it.",
    ])


# ---------------------------------------------------------------- 10. the August 2026 update (Google's own example)
def ex_limited_by_budget():
    target, actual, custom = 10, 5, 7
    return "\n".join([
        "Inputs: the figures in Google's example for the 17 August 2026 change, a target CPA of $10 and a recent actual CPA of $5, and its custom target of $7.", "",
        f"- The recent actual CPA is {usd(actual, 0)} ÷ {usd(target, 0)} = {pct(actual / target)} of the target, so the campaign had been {pct(1 - actual / target)} below it.",
        f"- Google says the campaign now delivers closer to {usd(target, 0)}; setting the target to {usd(actual, 0)} keeps performance near {usd(actual, 0)}, and a target of {usd(custom, 0)} is {f(custom / actual, 2)} times the recent actual.",
    ])


EXAMPLES = {
    "click-types": ex_click_types,
    "auctions": ex_auctions,
    "budget-only": ex_budget_only,
    "tcpa": ex_tcpa,
    "troas": ex_troas,
    "device-target": ex_device_target,
    "impression-share": ex_impression_share,
    "manual-cpc": ex_manual_cpc,
    "bid-simulator": ex_bid_simulator,
    "target-simulator": ex_target_simulator,
    "limited-by-budget": ex_limited_by_budget,
}


# ---------------------------------------------------------------- page handling
def block_re(eid):
    return re.compile(rf"(<!-- example:{re.escape(eid)} -->)(.*?)(<!-- /example:{re.escape(eid)} -->)", re.S)


def norm(s):
    return "\n".join(line.rstrip() for line in s.strip().splitlines())


def main(argv):
    mode = argv[1] if len(argv) > 1 else ""
    rendered = {eid: fn() for eid, fn in EXAMPLES.items()}
    if mode == "":
        for eid, text in rendered.items():
            print(f"<!-- example:{eid} -->\n{text}\n<!-- /example:{eid} -->\n")
        return 0
    if mode not in ("--check", "--write"):
        print(__doc__)
        return 2
    target = Path(argv[2]) if len(argv) > 2 else PAGE
    if not target.exists():
        print(f"page not found: {target}")
        return 1
    page = target.read_text(encoding="utf-8")
    bad = 0
    for eid, text in rendered.items():
        m = block_re(eid).search(page)
        if not m:
            print(f"MISSING block: example:{eid}")
            bad += 1
            continue
        if mode == "--write":
            page = page[:m.start(2)] + "\n" + text + "\n" + page[m.end(2):]
        elif norm(m.group(2)) != norm(text):
            bad += 1
            old, new = norm(m.group(2)).splitlines(), norm(text).splitlines()
            for i in range(max(len(old), len(new))):
                a = old[i] if i < len(old) else "(nothing)"
                b = new[i] if i < len(new) else "(nothing)"
                if a != b:
                    print(f"DIFFERS example:{eid} line {i + 1}\n  page:   {a}\n  script: {b}")
                    break
    for eid in re.findall(r"<!-- example:([a-z0-9-]+) -->", page):
        if eid not in EXAMPLES:
            print(f"page has a block the script does not compute: example:{eid}")
            bad += 1
    if mode == "--write":
        target.write_text(page, encoding="utf-8")
        print(f"wrote {len(rendered) - bad} block(s) into {target.name}")
        return 1 if bad else 0
    print("OK: every worked-example block matches the script" if not bad else f"{bad} problem(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
