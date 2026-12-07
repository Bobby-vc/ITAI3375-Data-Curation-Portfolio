# Synthetic Reviews for an Underrepresented Group, and Why I Rejected Them

**Original course item:** Lab 11, Generate and Evaluate a Synthetic Dataset (Module 11, October 2026)

## What this is

In the clothing review data from folder 13, customers 65 and over wrote only 173 negative reviews that use fit words, against 3,178 from customers under 65. That's about 18 times fewer. I generated 100 synthetic fit complaint reviews to fill that gap, then compared them against both real groups. I saved the gap statement and a four part success test before generating anything.

## Results

| Measure | Synthetic 65+ | Real 65+ | Real under 65 |
|---|---|---|---|
| Median words | 52 | 71 | 69 |
| Distinct 3 word sequences (higher is less repetitive) | 0.769 | 0.926 | 0.925 |
| Names their usual size | 65% | 21.4% | 19.1% |
| Says it "runs" small or large | 56% | 12.1% | 8.7% |
| Praises fabric or color | 40% | 14.5% | 14.8% |
| Gives height or weight | 5% | 13.3% | 22.9% |

Age, clothing class, and star rating matched by design (copied from real rows). Everything else failed: the synthetic reviews are shorter, far more repetitive ("the fabric is a" shows up in 13 of 100), and describe fit problems much more neatly than real people do.

**Decision: don't train on it.** It closes the count gap, not the real gap.

## Files

* synthetic_dataset_report.pdf: the report, including how it was generated and every comparison
* synthetic_fit_reviews_65plus.csv: all 100 rows, each marked SYNTHETIC in a source column

## Reflection

Writing the success test before generating is what kept me honest. Reading the synthetic reviews one at a time, they look fine. The numbers are what showed they're too tidy, and a classifier trained on tidy complaints would miss how real older customers describe fit problems.

Limits I'd fix: the generator had read real reviews from this dataset earlier in the same session, only 25 of the 100 rows were reviewed one by one, and most comparisons are keyword based. The better path for this gap is probably targeted labeling of the real 65+ reviews that exist, plus collecting more, not generating them.
