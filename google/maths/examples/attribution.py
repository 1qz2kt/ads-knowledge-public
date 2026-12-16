#!/usr/bin/env python3
"""Worked examples for google/maths/attribution.md (roadmap card G-08). Python 3.9+, standard library only.

  python3 -I google/maths/examples/attribution.py                  print every example block (what the page must contain)
  python3 -I google/maths/examples/attribution.py --check [page]   exit 1 if a block in the page differs from the script
  python3 -I google/maths/examples/attribution.py --write [page]   rewrite the blocks in the page from the script

[page] is the path of a copy of the page to read (the mutation test passes a doctored copy); it defaults to the real page.

The page holds one block per example, between "<!-- example:ID -->" and "<!-- /example:ID -->", and the block is exactly
what this script prints for ID, so no number in a worked example is typed by hand. Inputs are either quoted from a
Google page (the comment above each input names it) or marked "illustrative input, not a benchmark".
Google publishes no formula for data-driven attribution or for modelled conversions: the "removal effect" shares and the
bridge from sales to reported numbers are our own arithmetic, not Google's calculation. The hashes are real SHA-256.
"""
import hashlib
import re
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path

PAGE = Path(__file__).resolve().parent.parent / "attribution.md"


# ---------------------------------------------------------------- formatting
def rnd(x, nd):
    return Decimal(repr(float(x))).quantize(Decimal(1).scaleb(-nd), rounding=ROUND_HALF_UP)


def f(x, nd=2):
    return f"{rnd(x, nd):,.{nd}f}"


def usd(x, nd=2):
    return "$" + f(x, nd)


def pct(x, nd=1):
    return f"{f(100 * x, nd)}%"


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    out += ["| " + " | ".join(str(c) for c in row) + " |" for row in rows]
    return "\n".join(out)


# ---------------------------------------------------------------- 1. who gets the credit
# Inputs quoted from the Analytics Help page on data-driven attribution (read 2026-12-17): a 3% key-event probability
# that falls to 2% when one ad exposure is removed.
GA_WITH, GA_WITHOUT = 0.03, 0.02
# Illustrative input, not a benchmark: one buyer, three ad interactions in order, and the chance of buying for a
# similar buyer with the whole path and with each interaction removed. Order value $100.
PATH = ["YouTube video view", "Display click", "Search click"]
P_ALL = 0.030
P_WITHOUT = {"YouTube video view": 0.027, "Display click": 0.024, "Search click": 0.018}
ORDER = 100


def removal_shares():
    """Our textbook-style 'removal effect' split (not Google's model): each interaction gets the drop in purchase
    chance when it is taken out of the path, divided by the sum of all the drops."""
    drops = {k: P_ALL - P_WITHOUT[k] for k in PATH}
    tot = sum(drops.values())
    return drops, {k: drops[k] / tot for k in PATH}


def ex_credit():
    gain = (GA_WITH - GA_WITHOUT) / GA_WITHOUT
    drops, shares = removal_shares()
    rows = []
    for k in PATH:
        last = ORDER if k == PATH[-1] else 0
        rows.append([k, pct(P_WITHOUT[k]), f(100 * drops[k], 1) + " points", f(shares[k], 3), usd(last), usd(ORDER * shares[k])])
    rows.append(["Total", "", f(100 * sum(drops.values()), 1) + " points", f(sum(shares.values()), 3), usd(ORDER),
                 usd(sum(ORDER * s for s in shares.values()))])
    return "\n".join([
        "Part A. Google's own numbers (Analytics Help, data-driven attribution): the chance of a key event is "
        f"{pct(GA_WITH, 0)} with an ad exposure and {pct(GA_WITHOUT, 0)} without it.", "",
        f"- Extra chance from the exposure: {pct(GA_WITH, 0)} − {pct(GA_WITHOUT, 0)} = {f(100 * (GA_WITH - GA_WITHOUT), 0)} percentage point; relative to {pct(GA_WITHOUT, 0)} that is a rise of {pct(gain, 0)}.", "",
        f"Part B. Illustrative input, not a benchmark: one buyer, one {usd(ORDER, 0)} order, three interactions, and a purchase chance of {pct(P_ALL)} for a similar buyer who sees the whole path.", "",
        table(["Interaction", "Chance with it removed", "Drop when removed", "Removal-effect share", "Last click gets", "Removal-effect split gets"], rows), "",
        "- Last click puts the whole order on the final interaction. The removal-effect split spreads it by how much each removal lowers the chance; Google does not publish its own method, so this split is not what Google reports.",
        f"- The shares add to {f(sum(shares.values()), 3)} and the split adds to {usd(sum(ORDER * s for s in shares.values()))}: credit is shared, not added.",
    ])


# ---------------------------------------------------------------- 2. windows and dates
# Defaults quoted from "About conversion windows" (read 2026-12-17): click-through 30 days, engaged-view 3 days,
# view-through 1 day. Days and hours of the contacts and purchases below are illustrative input, not a benchmark.
WIN = {"click": 30, "engaged-view": 3, "view": 1}
# (buyer, kind of ad interaction, interaction day, purchase day, purchase value in USD); all illustrative
BUYERS = [
    ("P1", "click", 1, 1, 100), ("P2", "click", 1, 3, 100), ("P3", "click", 2, 3, 100),
    ("P4", "click", 2, 20, 100), ("P5", "click", 3, 40, 100), ("P6", "view", 3, 3, 100), ("P7", "view", 3, 5, 100),
]
SPEND_DAY = {1: 100, 2: 100, 3: 100}


def counted(b):
    return b[3] - b[2] <= WIN[b[1]]


def ex_dates():
    rows = []
    for b in BUYERS:
        gap = b[3] - b[2]
        rows.append([b[0], b[1], f"Day {b[2]}", f"Day {b[3]}", gap, WIN[b[1]], "yes" if counted(b) else "no"])
    ok = [b for b in BUYERS if counted(b)]
    days = sorted(set(SPEND_DAY) | {b[3] for b in ok})
    clicks_ok = [b for b in ok if b[1] == "click"]
    views_ok = [b for b in ok if b[1] == "view"]
    by_click = {d: sum(b[2] == d for b in clicks_ok) for d in days}
    by_conv = {d: sum(b[3] == d for b in clicks_ok) for d in days}
    by_view = {d: sum(b[3] == d for b in views_ok) for d in days}
    rows2 = [[f"Day {d}", usd(SPEND_DAY.get(d, 0), 0), by_click[d], by_conv[d], by_view[d]] for d in days]
    rows2.append(["Total", usd(sum(SPEND_DAY.values()), 0), sum(by_click.values()), sum(by_conv.values()), sum(by_view.values())])
    late = [b[0] for b in BUYERS if not counted(b)]
    return "\n".join([
        f"Inputs: window lengths are Google's defaults ({WIN['click']} days click-through, {WIN['engaged-view']} days engaged-view, {WIN['view']} day view-through); buyers, days and values are illustrative input, not a benchmark.", "",
        table(["Buyer", "Kind of interaction", "Interaction", "Purchase", "Days between", "Window (days)", "Counted"], rows), "",
        f"- Not counted: {', '.join(late)}. A view-through purchase after more than {WIN['view']} day, and a click purchase after more than {WIN['click']} days, fall outside the default windows.", "",
        table(["Day", "Spend", "Click conversions dated by the click", "Click conversions dated by the conversion", "View-through conversions (separate column, by conversion date)"], rows2), "",
        f"- Both click columns total {sum(by_click.values())}: the date rule moves conversions between days and adds none. The {sum(by_view.values())} view-through conversion is kept in its own column because view-through conversions are reporting only in most campaign types, not in the main Conversions column.",
        f"- By click date Day 1 shows {by_click[1]} conversions and Day 3 shows {by_click[3]}; by conversion date Day 1 shows {by_conv[1]} and Day 3 shows {by_conv[3]}.",
    ])


# ---------------------------------------------------------------- 3. modelling thresholds
# Wordings: consent mode modelling page "a daily ad click threshold of 700 ad clicks over a 7 day period, per country and
# domain grouping"; "How to improve your modeling" page "100 clicks per day, per country and domain grouping", required
# for basic and not for advanced consent mode (both read 2026-12-17). Daily clicks of the groupings are illustrative.
T_WEEK, T_DAYS, T_DAY = 700, 7, 100
GROUPS = [
    ("Group 1", [100] * 7),
    ("Group 2", [60, 60, 60, 60, 60, 60, 60]),
    ("Group 3", [0, 0, 0, 0, 0, 0, 700]),
    ("Group 4", [120, 90, 110, 100, 100, 100, 100]),
    ("Group 5", [200, 200, 200, 200, 0, 0, 0]),
]
# Google's example on the consent mode modelling page: 12 of 62 conversions lost, shown as a 19% drop
EX_LOST, EX_TOTAL = 12, 62


def ex_threshold():
    rows = []
    for name, d in GROUPS:
        s = sum(d)
        a = s >= T_WEEK
        b_avg = s / len(d) >= T_DAY
        b_each = all(x >= T_DAY for x in d)
        rows.append([name, " ".join(map(str, d)), s, "yes" if a else "no", f(s / len(d), 0), "yes" if b_avg else "no", "yes" if b_each else "no"])
    return "\n".join([
        f"Inputs: the two thresholds are Google's wordings ({T_WEEK} clicks over {T_DAYS} days; {T_DAY} clicks per day). The daily clicks of each country and domain grouping are illustrative input, not a benchmark.", "",
        table(["Grouping", "Clicks on days 1 to 7 (space-separated)", "7-day total", f"Total of at least {T_WEEK}", "Average per day", f"Average of at least {T_DAY}", f"Every day at least {T_DAY}"], rows), "",
        f"- {T_WEEK} ÷ {T_DAYS} = {f(T_WEEK / T_DAYS, 0)}: the arithmetic is equal. Nothing on the pages says the two conditions are the same, and the second names basic consent mode only.",
        f"- Group 3 passes the total test and fails the every-day test; Group 5 passes the total and the average tests and fails the every-day test: the wording decides the answer.",
        f"- Not a threshold: Google's consent mode page gives an example of {EX_LOST} of {EX_TOTAL} conversions lost, which is {pct(EX_LOST / EX_TOTAL, 0)} (F27).",
    ])


# ---------------------------------------------------------------- 4. matching with enhanced conversions
def normalise_email(e):
    """Developer docs: trim, lowercase; for gmail.com and googlemail.com also remove periods from the part before @
    and delete the first '+' and everything after it up to the '@'."""
    e = e.strip().lower()
    local, _, domain = e.partition("@")
    if domain in ("gmail.com", "googlemail.com"):
        local = local.split("+")[0].replace(".", "")
    return local + "@" + domain


def normalise_phone(p, cc="1"):
    digits = re.sub(r"\D", "", p)
    return "+" + (digits if digits.startswith(cc) and len(digits) > 10 else cc + digits)


def sha(s):
    return hashlib.sha256(s.encode("utf-8")).hexdigest()


# Illustrative input, not a benchmark: three ways the same shopper may type an address
EMAILS = ["  Jane.Doe+Offers@Gmail.com ", "jane.doe@gmail.com", "janedoe@gmail.com"]
PHONE = "(415) 555-0123"
# bridge to matching (illustrative): sent 20, matched 12
SENT, MATCHED = 20, 12


def ex_hash():
    target = sha("janedoe@gmail.com")
    rows = [[repr(e), normalise_email(e), sha(normalise_email(e))[:12] + "…", "yes" if sha(normalise_email(e)) == target else "no"] for e in EMAILS]
    raw = sha(EMAILS[0])
    ph = normalise_phone(PHONE)
    return "\n".join([
        "Inputs: illustrative input, not a benchmark. The shopper's addresses and phone number are made up; the rules are the Google Ads API developer documentation's.", "",
        table(["As typed", "After trim, lowercase and the Gmail rules", "SHA-256 (first 12 of 64 hex characters)", "Same hash as janedoe@gmail.com"], rows), "",
        f"- Full hash of the normalised address: `{target}` ({len(target)} characters).",
        f"- Hashing the address as typed, with no normalising, gives `{raw[:12]}…`, not the same hash: {'no match' if raw != target else 'match'}.",
        f"- The phone number typed as {PHONE} becomes `{ph}` (E.164) and hashes to `{sha(ph)}`.",
        f"- Match rate when {SENT} hashed records are sent and {MATCHED} are matched to signed-in Google accounts: {MATCHED} ÷ {SENT} = {pct(MATCHED / SENT, 0)}. Google gives no typical match rate.",
    ])


# ---------------------------------------------------------------- 5. the bridge: real sales to reported conversions
# Every input is illustrative input, not a benchmark.
ORDERS = 200
NO_AD = 80
OUT_OF_WINDOW = 12
LINKED = 84
EMAIL_SENT = 20
EMAIL_MATCH = 12
MODELLED = 8
SPEND = 5200


def bridge():
    s1 = ORDERS - NO_AD
    s2 = s1 - OUT_OF_WINDOW
    unlinked = s2 - LINKED
    observed = LINKED + EMAIL_MATCH
    still_unlinked = unlinked - EMAIL_MATCH
    reported = observed + MODELLED
    return dict(s1=s1, s2=s2, unlinked=unlinked, observed=observed, still=still_unlinked, reported=reported)


def ex_bridge():
    b = bridge()
    rows = [
        ["1", "Real orders in the week", "", ORDERS, ORDERS],
        ["2", "Orders with no Google Ads interaction at all", f"− {NO_AD}", "", b["s1"]],
        ["3", "Orders whose last interaction is older than the window", f"− {OUT_OF_WINDOW}", "", b["s2"]],
        ["4", "Of these, linked to an interaction by the normal tag", f"{LINKED}", LINKED, ""],
        ["5", "Of these, not linked (cookie, consent, device)", f"{b['s2']} − {LINKED}", b["unlinked"], ""],
        ["6", "Recovered by enhanced conversions matching", f"+ {EMAIL_MATCH}", EMAIL_MATCH, b["observed"]],
        ["7", "Still not linked", f"{b['unlinked']} − {EMAIL_MATCH}", b["still"], ""],
        ["8", "Added by modelling", f"+ {MODELLED}", MODELLED, b["reported"]],
    ]
    return "\n".join([
        "Inputs: every number is illustrative input, not a benchmark; it is not Google data and not typical of any account.", "",
        table(["Step", "What happens", "Working", "Orders in the step", "Running total"], rows), "",
        f"- Reported conversions: {b['reported']} (which is {pct(b['reported'] / ORDERS, 0)} of the {ORDERS} real orders). Of the {b['reported']}: {b['observed']} are observed and {MODELLED} are modelled, a modelled share of {pct(MODELLED / b['reported'], 1)}.",
        f"- With a spend of {usd(SPEND, 0)}: {usd(SPEND, 0)} ÷ {b['reported']} = {usd(SPEND / b['reported'])} per reported conversion, and {usd(SPEND, 0)} ÷ {ORDERS} = {usd(SPEND / ORDERS)} per real order. The first is not wrong and the second is not Google's number: they answer different questions.",
        f"- Modelling reports {MODELLED} of the {b['still']} orders still unlinked at step 7; the other {b['still'] - MODELLED} are not reported as modelled in this illustration; Google says it reports modelled conversions only when it is highly confident.",
        f"- Under last click or under data-driven attribution the total stays {b['reported']}: the model splits the credit between campaigns and does not change the count.",
    ])


# ---------------------------------------------------------------- self checks
def selfcheck():
    bad = []
    _, sh = removal_shares()
    if abs(sum(sh.values()) - 1) > 1e-9:
        bad.append("removal-effect shares do not add to 1")
    if normalise_email(EMAILS[0]) != "janedoe@gmail.com" or normalise_email(EMAILS[1]) != "janedoe@gmail.com":
        bad.append("Gmail normalisation changed")
    if normalise_phone(PHONE) != "+14155550123":
        bad.append("phone normalisation changed")
    b = bridge()
    if b["still"] < MODELLED or b["reported"] > ORDERS:
        bad.append("bridge steps are inconsistent")
    return bad


EXAMPLES = {
    "credit": ex_credit,
    "dates": ex_dates,
    "threshold": ex_threshold,
    "hash": ex_hash,
    "bridge": ex_bridge,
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
    for msg in selfcheck():
        print("script check failed:", msg)
        bad += 1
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
