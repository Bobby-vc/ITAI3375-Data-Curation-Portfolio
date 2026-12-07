"""One Fit Record pilot (ITAI 3375 midterm, Akinbobola Akinpelu).

Tests the riskiest assumption in the plan: that the customer's fit tag
(small / fit / large) is trustworthy enough to decide which styles get a
"runs small" or "runs large" note.

Run:  python fit_pilot.py --data ../data/renttherunway_final_data.json --out output
Needs: Python 3.9+ and pandas. Runs in under a minute on a laptop.
"""
import argparse
import hashlib
import json
import math
import re
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

EXPECTED_SHA256 = "015dd071b6752f44c515ce235242753cce1043d40c2c6e965b24ae768734e7d6"
EXPECTED_COLUMNS = {
    "fit", "user_id", "bust size", "item_id", "weight", "rating", "rented for",
    "review_text", "body type", "review_summary", "category", "height", "size",
    "age", "review_date",
}
PILOT_YEAR = 2017            # deliberate subset: the most recent full year in the file
MIN_REVIEWS_FOR_NOTE = 20    # a style needs this many usable reviews before it gets any note
NOTE_SHARE = 0.25            # at least this share of reviews must point the same way
CATEGORY_FIXES = {"skirts": "skirt", "sweatershirt": "sweatshirt", "party: cocktail": "party"}

# Phrases a shopper uses when the size was off. Kept simple on purpose so a person can audit them.
SMALL = [r"runs? small", r"ran small", r"too small", r"too tight", r"size up", r"sized up",
         r"go up a size", r"went up a size", r"(could ?n[o']?t|did ?n[o']?t|would ?n[o']?t|wouldn't|couldn't|didn't) zip",
         r"smaller than (i )?expected", r"should have (gotten|ordered|rented) (a )?(bigger|larger)"]
LARGE = [r"runs? (big|large)", r"ran (big|large)", r"too (big|large|loose)", r"size down", r"sized down",
         r"go down a size", r"went down a size", r"swimming in", r"bigger than (i )?expected",
         r"should have (gotten|ordered|rented) (a )?smaller"]
STAFF_RE = re.compile(r"stylist review|rtr team review|team review|rtr stylist|staff review", re.I)
BOOTSTRAP_RUNS = 200
TRUE = [r"true to size", r"\btts\b", r"fit(s|ted)? perfectly", r"perfect fit", r"fit like a glove"]
SMALL_RE, LARGE_RE, TRUE_RE = (re.compile("|".join(p), re.I) for p in (SMALL, LARGE, TRUE))


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def wilson_low(k, n, z=1.96):
    if n == 0:
        return 0.0
    p = k / n
    d = 1 + z * z / n
    c = p + z * z / (2 * n)
    a = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return (c - a) / d


def text_signal(text):
    t = text or ""
    s, l, tr = bool(SMALL_RE.search(t)), bool(LARGE_RE.search(t)), bool(TRUE_RE.search(t))
    if s and not l:
        return "small"
    if l and not s:
        return "large"
    if s and l:
        return "mixed"
    if tr:
        return "fit"
    return "none"


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", default="output")
    args = ap.parse_args()
    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    log = {"started": time.strftime("%Y-%m-%d %H:%M:%S"), "steps": [], "failures": []}

    def step(name, **kw):
        log["steps"].append({"step": name, **kw})
        print(f"[{name}] " + ", ".join(f"{k}={v}" for k, v in kw.items()))

    # 1. INGEST: prove which file we have before touching it
    digest = sha256(args.data)
    ok = digest == EXPECTED_SHA256
    step("ingest_checksum", sha256=digest, matches_expected=ok)
    if not ok:
        log["failures"].append("Checksum mismatch: this is not the file the pilot was built on.")
    raw = pd.read_json(args.data, lines=True, dtype=False)
    missing_cols = EXPECTED_COLUMNS - set(raw.columns)
    step("ingest_load", rows=len(raw), columns=len(raw.columns), missing_columns=sorted(missing_cols))
    if missing_cols:
        sys.exit("Schema check failed: " + ", ".join(sorted(missing_cols)))

    # 2. SUBSET: deliberate, not random
    raw["review_date_parsed"] = pd.to_datetime(raw["review_date"], errors="coerce")
    df = raw[raw["review_date_parsed"].dt.year == PILOT_YEAR].copy()
    step("subset", rule=f"review year == {PILOT_YEAR}", rows=len(df))

    # 3. VALIDATE: every rule records a reason; nothing is dropped silently
    df["age_num"] = pd.to_numeric(df["age"], errors="coerce")
    df["rating_num"] = pd.to_numeric(df["rating"], errors="coerce")
    df["words"] = df["review_text"].fillna("").str.split().str.len()
    reasons = pd.Series([[] for _ in range(len(df))], index=df.index)

    def flag(mask, code):
        for i in df.index[mask]:
            reasons[i].append(code)

    flag(df.duplicated(keep="first"), "exact_duplicate")
    flag(df.duplicated(["user_id", "item_id"], keep="first") & ~df.duplicated(keep="first"), "repeat_user_item")
    flag(~df["fit"].isin(["small", "fit", "large"]), "bad_fit_value")
    flag(df["words"] < 3, "text_under_3_words")
    # Found during the hand check: some reviews were written by Rent the Runway staff, not renters
    flag(df["review_summary"].fillna("").str.contains(STAFF_RE) | df["review_text"].fillna("").str.match(STAFF_RE), "staff_written")
    df["reasons"] = reasons
    quarantine = df["reasons"].str.len() > 0
    step("validate", checked=len(df), quarantined=int(quarantine.sum()),
         by_reason=pd.Series([r for rs in df.loc[quarantine, "reasons"] for r in rs]).value_counts().to_dict())

    # Field level problems are repaired or blanked, not used to drop the review
    bad_age = (df["age_num"] < 15) | (df["age_num"] > 90)
    df.loc[bad_age, "age_num"] = pd.NA
    step("blank_implausible_age", blanked=int(bad_age.sum()), rule="age under 15 or over 90")
    df["category_clean"] = df["category"].replace(CATEGORY_FIXES)
    df["rented_for_clean"] = df["rented for"].replace(CATEGORY_FIXES)
    step("fix_categories", changed=int((df["category_clean"] != df["category"]).sum()
                                        + (df["rented_for_clean"] != df["rented for"]).sum()))

    # 4. NORMALIZE measurements into numbers
    h = df["height"].str.extract(r"(\d+)' (\d+)")
    df["height_in"] = pd.to_numeric(h[0]) * 12 + pd.to_numeric(h[1])
    df["weight_lb"] = pd.to_numeric(df["weight"].str.replace("lbs", "", regex=False), errors="coerce")
    b = df["bust size"].str.extract(r"^(\d{2})(.+)$")
    df["band"] = pd.to_numeric(b[0], errors="coerce")
    df["cup"] = b[1]
    df["stars"] = df["rating_num"] / 2  # the file stores 1 to 5 stars doubled
    step("normalize", height_parsed=int(df["height_in"].notna().sum()), weight_parsed=int(df["weight_lb"].notna().sum()),
         bust_parsed=int(df["band"].notna().sum()))

    # 5. TEST THE RISKY ASSUMPTION, part 1: does the fit tag agree with what the renter wrote?
    # The keyword check only FLAGS reviews for a person to read. The hand check (hand_check_results.csv)
    # showed it is wrong most of the time, so flagged reviews are not removed.
    df["text_signal"] = (df["review_summary"].fillna("") + ". " + df["review_text"].fillna("")).map(text_signal)
    clean = df[~quarantine].copy()
    pd.crosstab(clean["fit"], clean["text_signal"]).to_csv(out / "label_vs_text.csv")
    opposite = ((clean["fit"] == "small") & (clean["text_signal"] == "large")) | \
               ((clean["fit"] == "large") & (clean["text_signal"] == "small"))
    fit_but_off = (clean["fit"] == "fit") & clean["text_signal"].isin(["small", "large"])
    clean["flag_for_review"] = opposite | fit_but_off
    step("label_vs_text", usable=len(clean), text_says_something=int((clean["text_signal"] != "none").sum()),
         opposite_direction=int(opposite.sum()), tagged_fit_but_text_says_off=int(fit_but_off.sum()))

    # 6. DECIDE: which styles get a note
    base_small = (clean["fit"] == "small").mean()
    base_large = (clean["fit"] == "large").mean()

    def decide(n, k_small, k_large):
        ss, ls = k_small / n, k_large / n
        if ss >= NOTE_SHARE and wilson_low(k_small, n) > base_small and ss >= 2 * ls:
            return "runs small"
        if ls >= NOTE_SHARE and wilson_low(k_large, n) > base_large and ls >= 2 * ss:
            return "runs large"
        return "no note"

    def notes(frame):
        g = frame.groupby("item_id")["fit"]
        res = pd.DataFrame({"n": g.size(), "small": g.apply(lambda x: (x == "small").sum()),
                            "large": g.apply(lambda x: (x == "large").sum())})
        res = res[res["n"] >= MIN_REVIEWS_FOR_NOTE].copy()
        res["note"] = [decide(n, a, b) for n, a, b in zip(res["n"], res["small"], res["large"])]
        return res

    res = notes(clean)
    res["small_share"] = res["small"] / res["n"]
    res["large_share"] = res["large"] / res["n"]

    # part 2: is there enough evidence? Resample each style's reviews and see if the note holds
    rng = np.random.default_rng(3375)
    tags = clean.groupby("item_id")["fit"].apply(lambda x: x.to_numpy())
    stab = []
    for item, row in res.iterrows():
        arr = tags[item]
        same = 0
        for _ in range(BOOTSTRAP_RUNS):
            smp = arr[rng.integers(0, len(arr), len(arr))]
            same += decide(len(smp), (smp == "small").sum(), (smp == "large").sum()) == row["note"]
        stab.append(same / BOOTSTRAP_RUNS)
    res["stability"] = stab

    # part 3: an independent check. Renters who rented more than once have a usual size.
    # If a style runs small, renters should be wearing a bigger size than their usual on it.
    allr = raw.drop_duplicates()[["user_id", "item_id", "size"]]
    usual = []
    for uid, grp in allr.groupby("user_id"):
        if len(grp) < 2:
            continue
        for idx, r in grp.iterrows():
            others = grp.drop(index=idx)
            usual.append((uid, r["item_id"], r["size"] - others["size"].median()))
    delta = pd.DataFrame(usual, columns=["user_id", "item_id", "size_vs_usual"]).drop_duplicates(["user_id", "item_id"])
    clean = clean.merge(delta, on=["user_id", "item_id"], how="left")
    dmean = clean.groupby("item_id")["size_vs_usual"].agg(["mean", "count"])
    res = res.join(dmean.rename(columns={"mean": "avg_size_vs_usual", "count": "repeat_renters"}))
    checkable = res[(res["note"] != "no note") & (res["repeat_renters"] >= 5)]
    agrees = ((checkable["note"] == "runs small") & (checkable["avg_size_vs_usual"] > 0)) | \
             ((checkable["note"] == "runs large") & (checkable["avg_size_vs_usual"] < 0))
    res.sort_values("n", ascending=False).to_csv(out / "style_fit_notes.csv")

    # part 4: what did the staff reviews do to the notes?
    with_staff = notes(df[~quarantine | df["reasons"].map(lambda r: r == ["staff_written"])])
    both = res[["note"]].join(with_staff[["note"]].rename(columns={"note": "note_with_staff"}), how="outer")
    staff_changed = int((both["note"].fillna("below minimum") != both["note_with_staff"].fillna("below minimum")).sum())
    step("decide_notes", styles_with_enough_reviews=len(res),
         runs_small=int((res["note"] == "runs small").sum()), runs_large=int((res["note"] == "runs large").sum()),
         stable_80pct=int(((res["note"] != "no note") & (res["stability"] >= 0.8)).sum()),
         notes_checkable_by_size=len(checkable), notes_agreeing_with_size=int(agrees.sum()),
         notes_changed_if_staff_reviews_kept=staff_changed,
         base_small=round(base_small, 4), base_large=round(base_large, 4))

    # 7. OUTPUTS: curated subset with personal data minimized, plus the quarantine with reasons
    keep = ["item_id", "size", "fit", "text_signal", "flag_for_review", "size_vs_usual", "stars", "category_clean", "rented_for_clean",
            "body type", "height_in", "weight_lb", "band", "cup", "age_num", "review_date_parsed"]
    cur = clean[keep].copy()
    # user_id is replaced by a salted hash so repeat renters can be grouped without the source ID
    cur.insert(0, "renter_key", clean["user_id"].map(lambda u: hashlib.sha256(("ofr2026:" + u).encode()).hexdigest()[:12]))
    cur.to_csv(out / "curated_2017.csv", index=False)
    q = df[quarantine][["user_id", "item_id", "review_date", "fit"]].copy()
    q["reasons"] = df.loc[quarantine, "reasons"].map(";".join)
    q.drop(columns=["user_id"]).to_csv(out / "quarantine_2017.csv", index=False)
    step("write_outputs", curated_rows=len(cur), quarantined_rows=len(q),
         dropped_fields="review_text, review_summary, user_id, raw age (kept as checked number)")

    # 8. EQUITY: what did our own filtering remove, by group?
    df["size_band"] = pd.cut(df["size"], [-1, 8, 16, 24, 58], labels=["0 to 8", "9 to 16", "17 to 24", "25 to 58"])
    eq = df.assign(removed=quarantine).groupby("size_band", observed=False)["removed"].agg(["size", "mean"])
    eq.columns = ["rows", "share_removed"]
    eq.to_csv(out / "removed_by_size_band.csv")
    step("equity_removed_by_size", table=eq.round(4).to_dict(orient="index"))

    log["finished"] = time.strftime("%Y-%m-%d %H:%M:%S")
    (out / "run_log.json").write_text(json.dumps(log, indent=2, default=str))
    print("done ->", out.resolve())


if __name__ == "__main__":
    main()
