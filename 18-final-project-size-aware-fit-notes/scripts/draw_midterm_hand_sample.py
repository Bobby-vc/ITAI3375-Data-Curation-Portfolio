"""Redraws the exact 100 reviews used in the hand check (seed 3375).

Run:  python draw_hand_sample.py --data ../data/renttherunway_final_data.json
Writes hand_sample.csv (with review text, for reading only; do not share it).
The verdicts for these 100 rows are in hand_check_results.csv.

Set A = 50 reviews the keyword rule flagged as disagreeing with the fit tag.
Set B = 50 reviews the rule did not flag.
The pool is 2017 reviews after removing exact duplicates and texts under 3 words.
(Staff written reviews were still in the pool, which is how they were found.)
"""
import argparse
import importlib.util
from pathlib import Path

import pandas as pd

spec = importlib.util.spec_from_file_location("fp", Path(__file__).with_name("fit_pilot.py"))
fp = importlib.util.module_from_spec(spec)
spec.loader.exec_module(fp)

ap = argparse.ArgumentParser()
ap.add_argument("--data", required=True)
args = ap.parse_args()

raw = pd.read_json(args.data, lines=True, dtype=False)
d = raw[pd.to_datetime(raw["review_date"], errors="coerce").dt.year == 2017].copy()
d = d[~d.duplicated()]
d = d[d["review_text"].fillna("").str.split().str.len() >= 3]
d["sig"] = (d["review_summary"].fillna("") + ". " + d["review_text"].fillna("")).map(fp.text_signal)
d["conf"] = ((d["fit"] == "fit") & d["sig"].isin(["small", "large"])) | \
            ((d["fit"] == "small") & (d["sig"] == "large")) | ((d["fit"] == "large") & (d["sig"] == "small"))
A = d[d["conf"]].sample(50, random_state=3375)
B = d[~d["conf"]].sample(50, random_state=3375)
out = pd.concat([A.assign(set="A"), B.assign(set="B")])[["set", "fit", "sig", "review_summary", "review_text"]]
out.reset_index().rename(columns={"index": "row"}).to_csv("hand_sample.csv", index=False)
print("wrote hand_sample.csv:", len(out), "rows")
