# Comparing Three Data Sources: Community, Academic, and Paid Vendor

**Original course item:** Lab 03, Compare Three Repositories for One Task (Module 03, September 2026)

## What this is

I needed English skincare reviews to train a model that tags four skin concerns (acne, dryness, oiliness, sensitivity). I compared one source from each category and scored them on five checks: license, provenance, quality, coverage, and maintenance.

| Source | Type |
|---|---|
| Sephora Products and Skincare Reviews (Kaggle) | Community upload |
| Amazon Reviews 2023 (McAuley Lab, UC San Diego) | Academic research release |
| Bright Data Sephora Dataset | Commercial data vendor |

## Key findings

* **Kaggle Sephora** fits the task best on paper (it has reviewer skin type) but its license couldn't be established (folder 05), and Sephora's terms ban using extracted data to train AI.
* **Amazon Reviews 2023** has the strongest provenance (a published paper and regular releases) but states no license and has no skin type field.
* **Bright Data** is the freshest, but no license is stated, samples are by request, there's a $250 minimum, and its contract says the data comes as is and the buyer must defend the vendor if the buyer's use infringes anyone's rights. The data still traces back to Sephora's site. Paying doesn't fix the permission problem; it just adds a bill.
* **Recommendation:** Amazon Reviews 2023, with conditions: email the lab to ask what uses they allow, keep it noncommercial, cite the paper, never republish raw text. If they say no, stop.

## What did not work

I couldn't download the Amazon beauty file, so that column has no quality counts. Amazon's Conditions of Use page wouldn't load. Bright Data's sample was request only and I never got one.

## Files

* repository_comparison.pdf: the five check table, risk assessment, and recommendation

## Reflection

This is the closest thing in my portfolio to vendor due diligence. Reading Bright Data's contract taught me to look for who carries the risk, not just what the data costs.

The honest weakness: the comparison is lopsided. I had quality numbers for one source and none for the other two, then recommended one of the unsampled ones. I flagged it, but if I did it again I'd get the Amazon file onto another machine before writing the recommendation, and send the email to the lab first so the recommendation didn't depend on an answer I didn't have yet.
