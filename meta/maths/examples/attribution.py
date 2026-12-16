#!/usr/bin/env python3
"""Worked examples for meta/maths/attribution.md. Python standard library only.

Every number in the page's worked examples comes from this file. The page marks each computed number as
    <!--c:KEY-->text<!--/c-->            (one value, inline)
    <!--table:KEY--> ... <!--/table-->   (a whole Markdown table)
and wraps each worked example in <!-- worked:ID --> ... <!-- /worked:ID -->, inside which no other number may be
typed (window names such as "7-day", day labels, clock times and fact numbers aside).

  python3 attribution.py --print          show every value and table
  python3 attribution.py --check [PAGE]   exit 1 if the page differs from what the script computes, if a worked
                                          example holds a hand-typed number, or if the script's own checks fail (there is no
                                          separate --selftest: they run here)
  python3 attribution.py --write [PAGE]   refill the marked values and tables in the page

Inputs are either Meta's own examples (cited on the page) or plain round numbers labelled "illustrative input,
not a benchmark". Nothing here is a typical value.

Two assumptions of this script, which no Meta page read states (the page says so):
  * an N-day window is N x 24 hours measured back from the conversion (no example sits near an edge);
  * a person who clicked or otherwise interacted is recorded under that kind only, so "view" means seen, with
    no click and no other interaction.
A third is ours too: a copy received at exactly 48 hours is still discarded (Meta says "within 48 hours").
"""
import argparse
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_PAGE = os.path.join(HERE, "..", "attribution.md")


def at(day, hour):
    """Hours since the start of Day 1."""
    return (day - 1) * 24 + hour


# ---- inputs: the illustrative week ---------------------------------------------------------------------------
SPEND = {1: 100, 2: 100}                      # USD per day, illustrative input; the ads run on Day 1 and Day 2
# (person, kind of contact, contact day, contact hour, purchase day, purchase hour); all illustrative input
PEOPLE = [
    ("A", "link", 1, 10, 1, 20),
    ("B", "link", 1, 12, 4, 12),
    ("C", "view", 2, 9, 2, 15),
    ("D", "save", 2, 11, 3, 9),
    ("E", "link", 1, 18, 12, 18),
    ("F", "view", 2, 10, 4, 10),
    ("G", "link", 2, 20, 3, 8),
]
CONTACT_WORDS = {"link": "clicked the link", "view": "saw the ad, no click", "save": "saved the ad (a non-link click)"}
# window name -> (kind of contact it looks for, days)
WINDOWS = {
    "c1": ("link", 1), "c7": ("link", 7), "c28": ("link", 28), "v1": ("view", 1), "e1": ("save", 1),
}
SETTINGS = [
    ("1-day click", ("c1",)),
    ("7-day click", ("c7",)),
    ("7-day click, 1-day view", ("c7", "v1")),
    ("7-day click, 1-day view, 1-day engage-through (each purchase once)", ("c7", "v1", "e1")),
    ("28-day click (reporting comparison only)", ("c28",)),
]
DAY_SETTING = ("c7", "v1")                    # the setting used for the day-by-day tables

# One buyer, two ads, to show which ad is credited: (ad, kind, contact day, contact hour); illustrative input
TWO_ADS = [("Ad X", "link", 1, 10), ("Ad Y", "view", 2, 9)]
TWO_ADS_PURCHASE = (2, 12)
TWO_ADS_SETTINGS = [("7-day click, 1-day view", ("c7", "v1")), ("1-day click, 1-day view", ("c1", "v1")),
                    ("1-day click", ("c1",))]

# ---- inputs: Meta's own examples -----------------------------------------------------------------------------
ORDERS = ("123", "456")                       # Meta's two order numbers (server event parameters page)
RES_CLICK, RES_VIEW, RES_ENGAGE = 5, 15, 3    # engage-through set-up page
INC_TOTAL, INC_INCREMENTAL = 100, 70          # "view results for incremental attribution" page
SEEN_DATE, CONV_DATE = "1 January", "2 January"   # Insights API action_report_time example
DEDUP_HOURS = 48                              # Meta: deduplicated only within 48 hours of the first event received

# ---- inputs: other illustrative numbers ----------------------------------------------------------------------
LATE_HOURS = (1, 50)                          # server copy arrives 1 hour or 50 hours after the browser copy
INC_SPEND = 1000
ORDER_VALUE, SHARES = 100, (0.75, 0.25)
OBSERVED, MODELLED, MOD_SPEND = 40, 10, 500


# ---- the rules as code ---------------------------------------------------------------------------------------
def in_window(person, window):
    _, kind, cd, ch, pd, ph = person
    want, days = WINDOWS[window]
    gap = at(pd, ph) - at(cd, ch)
    return kind == want and 0 <= gap <= days * 24


def credited(person, windows):
    """A purchase is counted once if any selected window holds a matching contact."""
    return any(in_window(person, w) for w in windows)


def ad_status(ad, windows):
    """'yes' or 'no' for the selected window of this contact's kind, or 'not selected'."""
    mine = [w for w in windows if WINDOWS[w][0] == ad[1]]
    if not mine:
        return "not selected"
    return "yes" if any(in_window(ad + TWO_ADS_PURCHASE, w) for w in mine) else "no"


def latest_touch(contacts, windows):
    """Meta's stated rule over the contacts inside a selected window (applying the windows first is our reading):
    the latest click or other interaction, or if there is none the latest view. Contacts are in the PEOPLE format."""
    for kinds in (("link", "save"), ("view",)):
        group = [c for c in contacts if c[1] in kinds and credited(c, windows)]
        if group:
            return max(group, key=lambda c: at(c[2], c[3]))
    return None


def last_touch(windows):
    """Which of the two ads gets the purchase."""
    won = latest_touch([ad + TWO_ADS_PURCHASE for ad in TWO_ADS], windows)
    return won[0] if won else "no ad"


def day_counts(counted):
    """Days shown, and the purchases on each by purchase date and by ad date."""
    days = sorted(set(SPEND) | {p[4] for p in counted})
    return (days, {d: sum(p[4] == d for p in counted) for d in days},
            {d: sum(p[2] == d for p in counted) for d in days})


def dedup(sends, hours=DEDUP_HOURS):
    """sends: (event_name, event_id, hour received). Returns how many events are counted: a copy with the same
    name and ID as one already counted, received within `hours` of that first one, is discarded."""
    first, counted = {}, 0
    for name, eid, t in sorted(sends, key=lambda s: s[2]):
        key = (name, eid)
        if key in first and t - first[key] <= hours:
            continue
        first.setdefault(key, t)
        counted += 1
    return counted


def money(x):
    return f"{x:,.2f}".replace(".00", "")


def per(spend, n):
    return money(spend / n) if n else "–"


def gap_text(hours):
    return f"{hours} hours" if hours <= 48 else f"{hours / 24:g} days"


def table(header, rows):
    out = ["| " + " | ".join(header) + " |", "|" + "|".join("---" for _ in header) + "|"]
    out += ["| " + " | ".join(str(c) for c in r) + " |" for r in rows]
    return "\n".join(out)


def compute():
    V, T = {}, {}
    total_spend = sum(SPEND.values())
    V["spend_day"] = money(SPEND[1])
    V["spend_total"] = money(total_spend)

    # Example 1: one action sent twice
    o1, o2 = ORDERS
    V["order1"], V["order2"] = o1, o2
    V["dedup_hours"] = str(DEDUP_HOURS)
    matched = [("Purchase", o1, 0), ("Purchase", o1, 0), ("Purchase", o2, 0), ("Purchase", o2, 0)]
    unmatched = [("Purchase", "b-" + o1, 0), ("Purchase", "s-" + o1, 0), ("Purchase", "b-" + o2, 0),
                 ("Purchase", "s-" + o2, 0)]
    rows = [("Two orders, each sent by Pixel and by server, same event ID on both copies", len(matched), dedup(matched)),
            ("The same, but the server copy carries a different ID from the browser copy", len(unmatched), dedup(unmatched))]
    for h in LATE_HOURS:
        sends = [("Purchase", o1, 0), ("Purchase", o1, h)]
        rows.append((f"One order: browser copy first, server copy with the same ID {h} hour{'s' if h != 1 else ''} later",
                     len(sends), dedup(sends)))
    T["dedup"] = table(("What is sent", "Copies received", "Events counted"), rows)
    V["dedup_sends"] = str(len(matched))
    V["dedup_events"] = str(dedup(matched))
    V["dedup_bad"] = str(dedup(unmatched))

    # Example 2: which purchases each window counts
    T["contacts"] = table(
        ("Person", "Contact with the ad", "When", "Purchase", "Time between"),
        [(p, CONTACT_WORDS[k], f"Day {cd} {ch:02d}:00", f"Day {pd} {ph:02d}:00", gap_text(at(pd, ph) - at(cd, ch)))
         for p, k, cd, ch, pd, ph in PEOPLE])
    names = list(WINDOWS)
    rows = [[person[0]] + ["yes" if in_window(person, w) else "" for w in names] for person in PEOPLE]
    rows.append(["Purchases counted"] + [sum(in_window(p, w) for p in PEOPLE) for w in names])
    T["windows"] = table(("Person", "1-day click", "7-day click", "28-day click (reporting only)", "1-day view",
                          "1-day engage-through"), rows)
    rows = []
    for label, windows in SETTINGS:
        n = sum(credited(p, windows) for p in PEOPLE)
        rows.append((label, n, per(total_spend, n)))
    T["settings"] = table(("Setting", "Purchases counted", "Spend per purchase (USD)"), rows)
    counts = {label: sum(credited(p, w) for p in PEOPLE) for label, w in SETTINGS}
    n_all = counts[SETTINGS[3][0]]
    V["n_people"] = str(len(PEOPLE))
    V["n_c1"] = str(counts["1-day click"])
    V["n_all"] = str(n_all)
    V["n_cv"] = str(counts["7-day click, 1-day view"])
    V["cpp_all"] = per(total_spend, n_all)
    V["cpp_c1"] = per(total_spend, counts["1-day click"])
    V["ratio_c1_all"] = f"{n_all / counts['1-day click']:g}"
    V["n_engage"] = str(sum(in_window(p, "e1") for p in PEOPLE))

    # Example 3: Meta's Results example
    V["res_click"], V["res_view"], V["res_engage"] = str(RES_CLICK), str(RES_VIEW), str(RES_ENGAGE)
    V["res_shown"] = str(RES_CLICK + RES_VIEW)
    V["res_all"] = str(RES_CLICK + RES_VIEW + RES_ENGAGE)

    # Example 4: credit shared by an advertiser's own model
    V["order_value"] = money(ORDER_VALUE)
    for i, s in enumerate(SHARES, 1):
        V[f"share{i}"] = f"{s:g}"
        V[f"value{i}"] = money(s * ORDER_VALUE)
    V["share_sum"] = f"{sum(SHARES):g}"
    V["value_sum"] = money(sum(s * ORDER_VALUE for s in SHARES))

    # Example 5: the same purchases, two dating rules
    V["seen_date"], V["conv_date"] = SEEN_DATE, CONV_DATE
    counted = [p for p in PEOPLE if credited(p, DAY_SETTING)]
    days, per_conv, per_imp = day_counts(counted)
    rows = []
    for d in days:
        by_conv, by_imp = per_conv[d], per_imp[d]
        spend = SPEND.get(d, 0)
        rows.append((f"Day {d}", money(spend), by_conv, per(spend, by_conv) if spend else "–",
                     by_imp, per(spend, by_imp) if spend else "–"))
    sum_conv, sum_imp = sum(per_conv.values()), sum(per_imp.values())
    rows.append(("Total", money(total_spend), sum_conv, per(total_spend, sum_conv),
                 sum_imp, per(total_spend, sum_imp)))
    T["days"] = table(("Day", "Spend (USD)", "Purchases, by purchase date", "Spend per purchase",
                       "Purchases, by ad date", "Spend per purchase"), rows)
    rows = []
    for d in days:
        spend = sum(v for k, v in SPEND.items() if k <= d)
        seen = [p for p in counted if p[4] <= d]
        day1 = sum(p[2] == 1 for p in seen)
        rows.append((f"Day {d}", money(spend), len(seen), per(spend, len(seen)), day1, per(SPEND[1], day1)))
    T["asof"] = table(("Read on the evening of", "Spend so far (USD)", "Purchases so far", "Spend per purchase so far",
                       "Of them, from Day 1's ads", "Day 1 spend per Day 1 purchase"), rows)
    V["cpp_day1_conv"] = per(SPEND[1], sum(p[4] == 1 for p in counted))
    V["cpp_day1_imp"] = per(SPEND[1], sum(p[2] == 1 for p in counted))
    V["n_day_set"] = str(len(counted))

    # Example 2: what the set-up page's Results rule (click plus view) would add up to
    V["n_clickview"] = str(sum(credited(p, ("c7", "v1")) for p in PEOPLE))

    # Which of two ads is credited
    T["lasttouch"] = table(("Setting", "Ad X: link click inside its window?", "Ad Y: view inside its window?",
                            "Purchase credited to"),
                           [(name, ad_status(TWO_ADS[0], w), ad_status(TWO_ADS[1], w), last_touch(w))
                            for name, w in TWO_ADS_SETTINGS])
    V["lt_gap_x"] = f"{at(*TWO_ADS_PURCHASE) - at(*TWO_ADS[0][2:])} hours"
    V["lt_gap_y"] = f"{at(*TWO_ADS_PURCHASE) - at(*TWO_ADS[1][2:])} hours"

    # Example 6: Meta's incremental example
    V["inc_total"], V["inc_inc"] = str(INC_TOTAL), str(INC_INCREMENTAL)
    V["inc_left"] = str(INC_TOTAL - INC_INCREMENTAL)
    V["inc_share"] = f"{100 * INC_INCREMENTAL / INC_TOTAL:g}%"
    V["inc_spend"] = money(INC_SPEND)
    V["inc_cpr_std"] = money(INC_SPEND / INC_TOTAL)
    V["inc_cpr_inc"] = money(INC_SPEND / INC_INCREMENTAL)
    V["inc_cpr_ratio"] = f"{INC_TOTAL / INC_INCREMENTAL:.2f}"

    # Example 7: observed plus modelled
    V["obs"], V["mod"], V["rep"] = str(OBSERVED), str(MODELLED), str(OBSERVED + MODELLED)
    V["mod_spend"] = money(MOD_SPEND)
    V["mod_share"] = f"{100 * MODELLED / (OBSERVED + MODELLED):g}%"
    V["cpr_rep"] = money(MOD_SPEND / (OBSERVED + MODELLED))
    V["cpr_obs"] = money(MOD_SPEND / OBSERVED)
    return V, T


def selfcheck():
    """Facts about the rules that must hold for any input; returns a list of failures."""
    bad = []
    for p in PEOPLE:
        if in_window(p, "c1") and not in_window(p, "c7") or in_window(p, "c7") and not in_window(p, "c28"):
            bad.append(f"click windows are not nested for person {p[0]}")
    counted = [p for p in PEOPLE if credited(p, DAY_SETTING)]
    _, per_conv, per_imp = day_counts(counted)
    if sum(per_conv.values()) != len(counted) or sum(per_imp.values()) != len(counted):
        bad.append("the day rows do not add up to the purchases counted")
    for p in PEOPLE:
        for name, windows in SETTINGS:
            if credited(p, windows) != (latest_touch([p], windows) is not None):
                bad.append(f"person {p[0]} under '{name}': counted and credited to an ad disagree")
    # the prose of example 2 names these three
    by_name = {p[0]: [w for w in WINDOWS if in_window(p, w)] for p in PEOPLE}
    if by_name["A"] != ["c1", "c7", "c28"] or by_name["E"] != ["c28"] or by_name["F"]:
        bad.append("the sentences about A, E and F no longer match the data")
    if dedup([("Purchase", "1", 0), ("Purchase", "1", DEDUP_HOURS)]) != 1:
        bad.append("a copy at exactly the window edge should be discarded")
    if dedup([("Purchase", "1", 0), ("Lead", "1", 0)]) != 2:
        bad.append("different event names must not be deduplicated")
    if last_touch(("c7", "v1")) != "Ad X":
        bad.append("an eligible click must beat a later view")
    return bad


# ---- page filling and checking -------------------------------------------------------------------------------
INLINE = re.compile(r"<!--c:([a-z0-9_]+)-->(.*?)<!--/c-->", re.S)
# A table region never runs into another table's marker, so an empty region cannot swallow the text after it.
BLOCK = re.compile(r"(<!--table:([a-z0-9_]+)-->\n)((?:(?!<!--/?table).)*?)(\n?<!--/table-->)", re.S)
WORKED = re.compile(r"<!-- worked:([a-z0-9-]+) -->(.*?)<!-- /worked:\1 -->", re.S)
NUMBER = re.compile(r"\d[\d,]*(?:\.\d+)?%?")


def fill(text, V, T):
    text = INLINE.sub(lambda m: f"<!--c:{m.group(1)}-->{V[m.group(1)]}<!--/c-->", text)
    return BLOCK.sub(lambda m: m.group(1) + T[m.group(2)] + "\n<!--/table-->", text)


def audit_untyped(text):
    """Numbers typed by hand inside a worked example."""
    bad = []
    for m in WORKED.finditer(text):
        s = INLINE.sub("", m.group(2))
        s = BLOCK.sub("", s)
        s = re.sub(r"<!--.*?-->", "", s, flags=re.S)
        s = re.sub(r"`[^`]*`", "", s)                            # code spans
        s = re.sub(r"\]\([^)]*\)", "]", s)                       # link targets
        s = re.sub(r"\bF\d+(?:[–-]F?\d+)?\b", "", s)             # fact numbers
        s = re.sub(r"\b\d+-day\b|\b\d\d:\d\d\b|\bDay \d+\b|\b(?i:example|step)\s+\d+\b", "", s)
        for line in s.splitlines():
            bad += [(m.group(1), tok, line.strip()[:100]) for tok in NUMBER.findall(line)]
    return bad


def check(path, V, T):
    text = open(path, encoding="utf-8").read()
    used = [m.group(1) for m in INLINE.finditer(text)] + [m.group(2) for m in BLOCK.finditer(text)]
    if not used:
        print("page holds no computed values")
        return 1
    missing = sorted({k for k in used if k not in V and k not in T})
    if missing:
        print("page uses keys the script does not compute:", ", ".join(missing))
        return 1
    rc = 0
    new = fill(text, V, T)
    if new != text:
        diff = [(i, a, b) for i, (a, b) in enumerate(zip(text.splitlines(), new.splitlines()), 1) if a != b]
        for i, a, b in diff[:10]:
            print(f"line {i}: page differs from the script\n  page:   {a[:160]}\n  script: {b[:160]}")
        if not diff:
            print("page differs from the script (line count changed)")
        rc = 1
    for ident, tok, line in audit_untyped(text):
        print(f"worked example '{ident}': number '{tok}' is typed by hand, not computed: {line}")
        rc = 1
    for msg in selfcheck():
        print("script check failed:", msg)
        rc = 1
    if rc == 0:
        print(f"check passed: {len(INLINE.findall(text))} computed values and {len(BLOCK.findall(text))} tables "
              f"match the script; {len(WORKED.findall(text))} worked examples hold no hand-typed number")
    return rc


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--print", action="store_true")
    ap.add_argument("--check", nargs="?", const=DEFAULT_PAGE, metavar="PAGE")
    ap.add_argument("--write", nargs="?", const=DEFAULT_PAGE, metavar="PAGE")
    o = ap.parse_args()
    V, T = compute()
    if o.check:
        return check(os.path.abspath(o.check), V, T)
    if o.write:
        path = os.path.abspath(o.write)
        text = open(path, encoding="utf-8").read()
        new = fill(text, V, T)
        if new != text:
            open(path, "w", encoding="utf-8").write(new)
            print(f"wrote {path}")
        else:
            print("page already up to date")
        return 0
    for k, v in V.items():
        print(f"{k} = {v}")
    for k, v in T.items():
        print(f"\n[{k}]\n{v}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
