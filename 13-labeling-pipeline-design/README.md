# Designing a Labeling Pipeline for Clothing Fit Reviews

**Original course item:** Lab 09, Design a Labeling Pipeline (Module 09, October 2026)

## What this is

A full design for labeling what customer reviews say about fit compared with the size label: the task, the decision it supports, the platform, the annotation guideline (the main deliverable), quality checks, and cost. Data: the public Women's E-Commerce Clothing Reviews dataset (22,641 reviews with text).

## Key pieces

* **Labels:** RUNS_SMALL, RUNS_LARGE, TRUE_TO_SIZE, MIXED, NO_FIT_INFO, UNSURE, plus an optional body area tag, with written edge rules (style isn't size, length only counts if tied to size, shrinking after washing is quality not sizing, sizing up and fitting means RUNS_SMALL).
* **Pilot:** I ran version 1.0 of the guideline on 40 real reviews. It sent **10 of 40 (25%) to UNSURE**, so I rewrote it into version 1.1 to cover the gaps.
* **Platform:** open source and self hosted (Label Studio, Apache 2.0), because in a real store reviews link to customer and order records. No model suggested labels until about 5,000 human labels exist, since people tend to accept whatever is prefilled.
* **Cost:** about **$8,350 for 22,641 reviews, roughly $0.37 per review**, before extra quality checks the cost sheet has no row for.

## Files

* labeling_pipeline_design.pdf: the full design and guideline
* labeling_cost_sheet.xlsx: the cost model with its assumptions

## Reflection

The guideline is the real deliverable, and it's untested. Version 1.1 was written by looking at the same 40 reviews it now handles, so of course it handles them. The pilot also had one labeler, so I could find gaps but couldn't measure agreement between people. Every pay rate and minutes per item number is an assumption. If I did this again, I'd hold back 20 fresh reviews before rewriting, and run the two person pilot before writing the cost sheet, because labeler disagreement is what drives the real cost.
