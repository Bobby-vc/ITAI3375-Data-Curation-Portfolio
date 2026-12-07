# Quality and Equity Audit of 5,000 Skincare Reviews

**Original course item:** Lab 05, Run a Full Quality Audit (Module 05, September 2026)

## What this is

A full quality audit of a random sample of 5,000 reviews (random_state=3375) from the first Sephora review file, covering seven quality dimensions and four equity checks. I also read 50 reviews by hand.

## Three biggest findings

1. **Missing on a schedule.** The recommend answer is missing on 100% of reviews from 2008 to 2016 and 0% from 2019 on. Anything using it as a label silently learns only from 2017 and later.
2. **Darker skin tones barely covered.** Deep shades are 2.5% of rows and fair to light shades are 64.6%. Only **7 of 249 products** have three or more reviews from deep tone shoppers, against 243 for fair to light. A "best for your skin tone" recommender would quietly fall back on lighter skinned reviewers' opinions.
3. **Free product reviews that can't be filtered.** In my hand sample, 6 of 50 reviewers got the product free. A keyword search across the sample then found **657 of 5,000 (13.1%)** mentioning a free product, gift, or sample box. Those average 4.50 stars versus 4.29 for the rest, and only 3.0% give 1 or 2 stars versus 11.2%.

**Hand sample:** 18 of 50 reviews had at least one problem (missing fields, free product, text damaged by removed line breaks, a rating contradicting the recommend answer, a makeup primer filed under skincare).

Other findings: no review ID was kept, so true duplicates can't be told apart from real follow up reviews; prices on 2008 reviews are 2023 list prices copied from a join; "Grey" and "gray" both appear as eye colors.

**Verdict:** fine for learning and prototypes, not for anything that makes claims about darker skin or treats star ratings as real satisfaction.

## Files

* quality_audit.pdf: the audit report
* quality_audit.ipynb: the notebook that produced every number, with outputs saved

## Reflection

The best finding here came from reading, not code. The automated profile never would have told me about free products; I noticed it by reading 50 reviews, then went back and counted. Same with "Grey" versus "gray", which the consistency scan missed because it only checks case and spacing.

What I'd change: the 657 is a keyword match, and I never hand checked how many of those matches were really incentivized. Two labs later (folder 11) I learned that keyword counts can overcount badly once you check them. I'd pull 50 of the 657 and read them before putting 13.1% in a summary. The deep tone comparison against Census figures is also only a ballpark, since skin tone and race aren't the same thing, which I said in the report.
