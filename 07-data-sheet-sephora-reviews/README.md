# A Complete Data Sheet for the Sephora Review Dataset

**Original course item:** Lab 04, Build a Complete Data Sheet (Module 04, September 2026)

## What this is

A data sheet (the "datasheets for datasets" idea, using the course template) for the Sephora Products and Skincare Reviews dataset. The rule for the template: write for a stranger who shows up two years from now with no context and no one to ask, and where you can't determine something, say so and say where you looked.

## Sections and what I found

* **Motivation:** created and uploaded by one Kaggle user. No funder named, no stated gap, no evidence Sephora approved it.
* **Composition:** 8,494 products with 27 fields; the first review file alone has 602,130 reviews with 19 fields and 339,017 distinct reviewer IDs. Missing values are patterned, not random: the recommend answer is missing on every review from 2008 to 2016 because the question didn't exist yet.
* **Collection:** two Python scrapers against Sephora's product API and Bazaarvoice's review API, March 2023. No sign anyone was asked for consent.
* **Processing:** the biggest finding in the sheet. The scraper code collects two fields, whether a reviewer is Sephora staff and whether the review was incentivized, but neither appears in the published files. Nobody using this data can filter out staff or paid reviews, and that can't be reversed.
* **Uses:** good for learning NLP and noncommercial prototypes. Not suitable for current pricing, training a commercial model, measuring real satisfaction, dermatology claims, or profiling reviewers.

## Files

* data_sheet_sephora_reviews.pdf: the completed template

## Reflection

The template forced me to label interpretation as interpretation, and I did that in the Motivation section where the uploader never says why the data exists. The hardest section was Processing, because I had to read the scraper code line by line to see what was collected versus what was published. That's where the missing staff and incentivized flags came from, and it's the finding I'm proudest of from the first half of the term.

What I'd add: a checksum for each file I examined, and the exact file list I checked. I examined the product file and only the first of five review files, and someone two years from now deserves to know that from the first page, not the middle.
