# Midterm: Curation Plan and Pilot for Clothing Fit Data

**Original course item:** Midterm Project, Curation Plan and Pilot (Module 10, October 2026). Done solo.

## What this is

A full curation plan plus a working Python pilot for one decision: should a clothing product page say "runs small, consider sizing up," "runs large," or nothing? The dataset is the Rent the Runway clothing fit reviews (192,544 reviews, collected by Misra, Wan, and McAuley for a 2018 research paper). The pilot runs on all 67,871 reviews from 2017 in under a minute.

## Key numbers

| | |
|---|---|
| Reviews in file / in 2017 pilot | 192,544 / 67,871 |
| Reviews read by hand | 100 (50 flagged by my rules, 50 not flagged) |
| Flagged reviews that really had a problem | 7 of 50 |
| Unflagged reviews that still had a problem | 6 of 50 |
| Staff written reviews in the whole file | 3,181 (1.65%), from 189 accounts |
| Styles with 20+ reviews | 913 |
| Notes produced / stable in 80%+ of resamples | 268 / 171 |
| Notes that agree with the size renters actually wore | 241 of 268 |
| Share of curated pilot data from the largest size band | 5.9% |

## The plan covers

Problem framing, dataset selection (four candidates on five checks), a lifecycle plan from appraisal to reuse, the quality audit, rights and risks, and governance. The raw data is never committed; the pipeline records a SHA256 checksum at ingest and stops if the file doesn't match.

## Files

* curation_plan.pdf: the written plan
* curation_plan_slides.pptx: the presentation
* pilot/: the pilot code, its README, the hand check results, and the outputs (curated 2017 data with no review text, style fit notes, quarantine list, run log)

## Reflection

The biggest lesson was that a clean looking column can answer the wrong question. Every row has a fit tag, but "fit" means "the size I wore fit." If a renter sized up and it fit, the tag still says "fit." The check that made me trust the notes was independent: for repeat renters, did they wear a bigger or smaller size than usual on this style?

The uncomfortable number is 7 of 50. My flagging rule mostly flagged reviews that were actually fine, and 6 of 50 unflagged reviews still had a real problem. The rule was better at sounding rigorous than at catching problems. Being solo also meant no second reader for those 100 verdicts. And the license question (Kaggle says CC BY 4.0, the original page only says "please cite") was still open when I submitted. I carried all three into the final project.
