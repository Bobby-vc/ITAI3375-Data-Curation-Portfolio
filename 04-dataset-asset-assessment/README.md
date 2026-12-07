# Is This Public Dataset Worth Using? An Asset Assessment

**Original course item:** Lab 02, Assess a Public Dataset as a Business Asset (Module 02, September 2026)

## What this is

A business case for one specific use of a free dataset: the Sephora Products and Skincare Reviews dataset on Kaggle (8,494 products and about 1 million skincare reviews, collected March 2023). The user I wrote for is a skincare buyer at a small retailer who doesn't have Sephora's sales data and has to decide which products to stock for dry, oily, and combination skin.

## Key findings

* **Sample:** 200 random reviews from the first of five review files. **44 of 200** had at least one problem: 39 missing the "would you recommend" answer, 24 missing skin type, 1 with no text, 0 with a rating that contradicted the recommend answer.
* Across that full file: 108 exact duplicate rows, and 82% of reviews are 4 or 5 stars, so products should be compared against each other, not read as "4.5 means great."
* Shelf life: product and price details go stale in about a year (already past). Review patterns for long running products hold maybe two to three years (near the edge).
* **Recommendation:** use it for a one time shortlist by skin type. Don't build an ongoing buying process on it until there's a fresh, licensed source.

## Files

* asset_assessment.pdf: the assessment, with assumptions listed

## Reflection

One of my listed assumptions was "using data collected from Sephora's website is fine for business decisions," with a note that legal should confirm. The very next assignment (folder 05) showed that was the weakest assumption in the whole document. I treated the license as a footnote when it should have been the first check. I also only sampled one of the five review files and said so, but I never went back to check the other four.
