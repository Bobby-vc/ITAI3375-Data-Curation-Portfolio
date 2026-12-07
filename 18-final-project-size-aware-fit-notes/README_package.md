# Size Aware Fit Notes: ITAI 3375 Final Project

Akinbobola Akinpelu · Houston City College · December 2026

A curated dataset that tells a clothing merchandiser which styles run small or large, for which size bands, and how sure we are. Built from Rent the Runway renter reviews (2016 and 2017), with ModCloth as a second store test.

## What's in this package

| Path | Deliverable |
|---|---|
| `curated/` | **1. The curated dataset** (outputs of the notebook) |
| `final_pipeline.ipynb` | **2. The supporting notebook**, already run, outputs saved |
| `docs/3_Data_Sheet.docx` | **3. The data sheet** (Module 04 template) |
| `docs/4_Governance_Plan.docx` | **4. The governance plan** (Module 12 structure) |
| `docs/5_Validation_Record.docx` | The validation record, with counts |
| `docs/6_Write_Up.docx` | **5. The short write up**, for a non technical reader |
| `hand_checks/` | Verdicts for the 200 reviews read by hand (no review text) |
| `scripts/` | Scripts that redraw the hand check samples (seed 3375) |
| `data/` | Empty. The notebook downloads the two raw files here |

## The curated files

| File | Rows | One row is |
|---|---|---|
| `style_fit_notes.csv` | 1,894 | A style with 20+ usable reviews: note, evidence, publish status |
| `style_band_fit_notes.csv` | 1,247 | A style within one size band |
| `modcloth_style_fit_notes.csv` | 312 | A ModCloth style (second store test) |
| `review_evidence.csv` | 115,387 | A usable review behind the notes, traceable by `source_file` and `source_row` |
| `quarantine.csv` | 4,227 | A removed row and its reason codes |
| `coverage_by_group.csv` | 3 tables | Coverage and removal by size band, age range, body type |
| `hand_check_summary.csv` | 4 checks | Hand check verdict counts |
| `run_log.json` | 1 | Every step's counts and any failures |

To use the notes, filter `style_fit_notes.csv` to `status == "publish"` (377 styles). Field meanings are in the data sheet, section 2.

## How to run

**Google Colab:** upload this ZIP, then in a cell run

```
!unzip -q Akinpelu_ITAI3375_Final_Project.zip
%cd Akinpelu_ITAI3375_Final_Project
```

then Runtime > Run all.

**Locally:** Python 3.9 or newer with pandas and numpy. Open `final_pipeline.ipynb` from this folder and run all cells.

The first cell downloads the two raw files (about 155 MB together) from the GitHub mirror and stops if either SHA256 doesn't match. A full run took about 34 seconds on my machine. Results are deterministic (seed 3375), so a rerun reproduces these files exactly.

## Results in one paragraph

377 style notes are publishable (203 runs small, 174 runs large). Renters' usual size agreed with 529 of 590 notes, and 79% on ModCloth. 186 notes were held because they weren't stable. Per size band notes found 15 cases the overall note hides. Only 5.5% of reviews come from the largest size band. 200 reviews were read by hand by one reader (an AI assistant): individual tags were wrong or misleading 4 to 13% of the time.

## Limits

The data stops in January 2018, the license is unresolved (Kaggle says CC BY 4.0, the source page only asks for a citation), and there was no second reader. Details in the data sheet and governance plan. Share with the class only until the license question is answered.

## Source and credit

Misra, R., Wan, M., and McAuley, J. (2018). Decomposing fit semantics for product size recommendation in metric spaces. RecSys 2018.

Built with help from Claude, an AI tool made by Anthropic, which wrote the code, made the hand check verdicts, and drafted the documents.
