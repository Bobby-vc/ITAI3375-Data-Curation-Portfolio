# Extraction Pipeline: My Own Job Application Files

**Original course item:** Lab 06, Build a Small Extraction Pipeline (Module 06, October 2026)

## What this is

My Downloads folder is full of resume versions, cover letters, and job posting notes, and I couldn't tell what I'd sent where. I built a Python pipeline that reads 17 of those files (Word, PDF, HTML, Markdown) and turns them into two queryable tables, saved as CSV and SQLite: one row per document and one row per employer and role. Every row links back to its source file.

## Key numbers

* **14 of 17 files extracted, 3 failed** (two Word lock files and a PDF that only held a link).
* **143 extracted values hand checked, 137 right (95.8%)**: documents table 55 of 56, targets table 32 of 36, skills 50 of 51.
* Every normalization rule is written down (N0 to N8), plus a privacy rule (P1): phone numbers, emails, street addresses, and reference names are never extracted.

## What the data told me

My newest resumes added cloud skills (Google Cloud, Docker, Kubernetes) but dropped my hardware skills (Arduino, Raspberry Pi, Jetson Nano, PLC programming). For aerospace and energy roles, hardware is my edge, and my newest general resume doesn't show it. That was a real, useful finding about myself.

## Files

* extraction_pipeline_report.pdf: the report, including the transformation record and every rule
* extraction_pipeline.ipynb: the pipeline notebook
* curated_output.csv: the documents table (no contact details)

## Reflection

The scariest failure didn't crash. My Lab 01 PDF read out one word per line, so 0 of its 5 job postings came out, and nothing flagged it. I added a layout mode fallback and a check that logs a "posting profile with no postings" as a partial failure. Silent failures are worse than loud ones.

Other honest misses: a notes file got classified as a resume because it used the words skills, experience, and projects; one bad rule (splitting at the last comma) produced 4 of my 6 wrong values. And my schema only knows 48 named tools, so my older retail resume, with skills like customer service and problem solving, shows up as almost nothing. Anyone coming from a trade or service job would be misrepresented the same way. First fixes: real file dates (only 7 of 14 documents had a usable one), and a stricter resume test.
