# License Trail: Is This CC BY 4.0 Label Real?

**Original course item:** Assignment 03, License Detective (Module 03, September 2026)

## What this is

The Sephora review dataset on Kaggle says CC BY 4.0. But the uploader didn't create the data; they scraped it from Sephora's site and from Bazaarvoice, the company that runs Sephora's reviews. So I traced whether the uploader had the right to apply that license at all. I checked ten sources and recorded what each one told me.

## The trail (summary)

* Kaggle page and metadata: CC BY 4.0, no mention of permission, empty source URL field.
* Uploader's GitHub: the MIT license covers the scraper code, not the data. The scraper pulled from Sephora's product API and Bazaarvoice's review API, with an access key in the code and advice to use a proxy to avoid being blocked.
* Sephora's Terms of Use: ban scraping and extracting data to train AI, and say reviewers own their reviews and license them to Sephora, not to anyone else.
* Bazaarvoice API terms: internal business use only, no storing pulled data.
* The CC BY 4.0 legal code itself: it can only pass along rights the licensor actually has.

**Bottom line:** I couldn't verify the license is valid. **Recommendation:** delay any product launch built on it, send the trail to legal the same day, and either get written permission or a paid export, or rebuild on a clearly licensed dataset.

## What I could not determine

Whether the uploader ever got permission; what the terms said in March 2023 (the Wayback Machine only gave me a 2026 capture); whose API key was used; what Kaggle makes uploaders promise (the page wouldn't load); and whether facts like prices are protected at all, which is a legal question I'm not qualified to answer.

## Files

* license_trail_record.pdf: the full ten step trail, findings, unknowns, and recommendation

## Reflection

This one changed my term. I had been planning a portfolio project on this exact dataset, and this trail is why my midterm and final moved to clothing fit data from a published research paper.

The hard part was keeping what I could prove separate from what I suspected. I made "What I could determine" and "What I could not determine" two separate lists on purpose. What I'd change: save a dated PDF of every terms page the moment I read it. Terms change, and I couldn't reconstruct what they said in 2023.
