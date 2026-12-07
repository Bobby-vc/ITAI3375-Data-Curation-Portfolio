# Final Project: Size Aware Fit Notes

**Original course items:** Final Project Blueprint, and Final Project: Curated Dataset and Documentation (Modules 13 to 16, December 2026). Builds directly on the midterm (folder 10). Done solo.

## What this is

A curated dataset that tells a clothing merchandiser which styles run small or large, **for which size bands**, and how sure we are. Built from 2016 and 2017 Rent the Runway renter reviews, with ModCloth (from the same research paper) as a second store test. Every note is backed by counts and rules a person can check. No model, no review text in anything shared.

## Key results

* **115,387 usable reviews** after quarantining 3,845 with a reason code each: 2,602 written by the rental company's own stylists, 1,049 with under 3 words of text, 136 exact duplicates, 63 repeat renter and style pairs. A check of 20 quarantined staff reviews confirmed every one was staff.
* **377 fit notes** passed both checks and are safe to publish. Of 590 candidate notes, 186 changed too easily when I resampled the reviews, so they're held back.
* **Independent check:** on styles my rules called "runs small," repeat renters wore about one and a half sizes bigger than their usual. That agreed with the note **90%** of the time.
* **Larger sizes are underserved:** only 5.5% of reviews come from the largest size band, and only 57 styles have enough of them to say anything. I found **15 styles** that looked fine overall but clearly ran small or large for one size band. One note per style hides that.
* **Second store:** on ModCloth the same rules agreed with renters' actual sizes **79%** of the time. Weaker, but the same direction.
* **Hand checks:** 200 reviews read across four samples. Depending on the sample, 4% to 13% of individual tags were wrong or misleading, which is why no single review decides anything.

## Where to start in this folder

1. **docs/6_Write_Up.docx**: two pages for a non technical reader
2. **docs/3_Data_Sheet.docx**: the full data sheet
3. **curated/style_fit_notes.csv** and **curated/style_band_fit_notes.csv**: the dataset itself
4. **docs/5_Validation_Record.docx** and **docs/4_Governance_Plan.docx**

## Files

| Path | What it is |
|---|---|
| blueprint.pdf | The project plan written before the build: dataset, five checks, questions, schedule, risks, fallback, and what's out of scope |
| README_package.md | The README that shipped with the submission |
| final_pipeline.ipynb | The notebook that produces everything, already run with outputs saved |
| curated/ | Style notes, size band notes, ModCloth notes, coverage by group, quarantine list, per review evidence (hashed IDs, no text), run log |
| docs/ | Data sheet, governance plan, validation record, write up |
| hand_checks/ | Verdicts for the 200 hand read reviews (no review text) |
| scripts/ | The pipeline script and the scripts that redraw each hand sample |
| data/README.txt | Where to get the raw files (not included) |

**Source data:** Rent the Runway and ModCloth fit data from Misra, Wan, and McAuley (RecSys 2018), listed at cseweb.ucsd.edu/~jmcauley/datasets.html. The pipeline checks each raw file's SHA256 before running.

## Reflection

What worked: carrying the midterm forward meant I spent the final improving answers instead of starting over. The size band split is the finding I care most about, because it's the shoppers in larger sizes who get hurt most by a wrong note and who are least represented in the data.

What I'd do differently, honestly:

* **Get a second reader.** I planned a volunteer second reader for the 200 hand checked reviews. It didn't happen, so every verdict is one reader's judgment, and I have no agreement score.
* **Own the hand checks myself.** Claude wrote the code and made the hand check verdicts. The project choices are mine, but the reading is where judgment gets built, and I'd do that part myself next time.
* **Answer the license question before building.** Kaggle lists CC BY 4.0, the original page only says "please cite." That conflict limits who I can share this with.
* **Use current data and more larger size reviews.** These reviews stop in January 2018, so this shows the method works, not which of today's clothes run small.
