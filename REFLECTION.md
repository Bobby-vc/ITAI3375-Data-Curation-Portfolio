# Looking Back on the Term

Akinbobola Akinpelu · ITAI 3375 · December 2026

## What changed in how I think about data

I came in thinking curation meant cleaning: drop the nulls, fix the typos, move on. I'm leaving thinking it means making decisions you can defend later. Can we legally use this? Who is missing from it? What should we refuse to collect? What does this label actually mean? Almost none of my most important findings this term were cleaning problems.

* In folder 05 the problem wasn't in the data at all. It was a license label that the uploader probably had no right to apply.
* In folder 08 the worst problem was who wasn't there: only 7 of 249 products had three or more reviews from shoppers with deep skin tones.
* In folder 10 the fit tag looked clean on every row, but "fit" meant "the size I wore fit," not "this style is true to size." A perfectly complete column was answering a different question than the one I was asking.
* In folder 15 the most important governance decision was what to leave out: free text notes, fingerprint data, and productivity scores.

## What was genuinely hard

**License questions with no clean answer.** I spent five pieces of work on the Sephora review dataset before concluding I couldn't recommend it for anything beyond learning. That felt like wasted effort at the time. Now I think it was the most useful thing that happened all term, because it's exactly the mistake a real team makes when a dataset fits the task perfectly. But I should have run the license trace first, not third.

**Access failures.** Hugging Face was blocked from my workspace (folder 12, so I never tested embeddings), the UCSD download page was blocked (folder 18, so I worked from a mirror), the Amazon file wouldn't download (folder 06), and the Wayback Machine wouldn't show 2023 terms (folder 05). Early on, my instinct was to work around these quietly. By the end I was listing them in a "what did not work" section, because a reader needs to know which numbers I never got.

**Working solo.** I did the midterm and final alone. That kept one voice and one set of numbers, but it means no hand check in this portfolio has a second reader. I never got an agreement score, and every guideline I wrote (especially folder 13) has only been tested by one person.

## Where I leaned on AI too much

I used Claude throughout the term, and I disclosed it in every report that used it. But being honest about it in the reports isn't the same as it being the right call.

In folder 08 I read 50 reviews myself, and that's where I found the pattern that 13.1% of reviews mention getting the product free. No automated scan would have shown me that. In later labs (folders 11, 12, 13, 14) and the final project, Claude made most of the hand check verdicts and wrote most of the code. The numbers are documented and reproducible, but I don't have the same firsthand feel for those datasets that I have for the Sephora reviews. Hand reading is where the judgment in this course gets built, and I handed a lot of it off.

If I took the course again, I would read every hand sample myself and use the AI as the second reader, then measure how often we agree. That would have fixed my solo problem and my AI problem at the same time.

## Habits I'm keeping

* **Write the test before building.** In folders 12 and 14 I saved the questions and the success test before writing any code or generating any data. It's the reason I could reject my own synthetic dataset in folder 14 instead of convincing myself it looked fine.
* **Report sample sizes and failures.** "44 of 200 had a problem" is useful. "The data has some quality issues" is not.
* **Separate what I found from what I assumed.** Almost every report here has an assumptions or limitations list. That started as a requirement and became how I think.

## Habits I'm changing

* **Check license and provenance first.** Before value, before quality.
* **Save evidence as I go.** Terms of service change (Sephora's changed during the term). Next time I save a dated PDF capture of every terms page I rely on, plus a checksum of every file.
* **Verify keyword counts by hand.** In folder 11 my keyword checks overcounted by a lot once spot checked. I didn't run that check on my keyword count in folder 08, and I should have.

## How this connects to my work

I supervise a stockroom at a clothing retailer. Folders 10, 13, 16, 17, and 18 are all about wrong size returns, which I physically process. Folder 15 is a scheduling tool for a store like mine, where shipment days need extra hands but state law keeps 14 and 15 year olds off the truck. This course gave me a way to turn things I see every week into data problems I can actually reason about, and to be honest about what the data can and can't say.
