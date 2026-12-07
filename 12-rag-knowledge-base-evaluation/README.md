# Building and Testing a Small Kubernetes Knowledge Base

**Original course item:** Lab 08, Build and Evaluate a Small Knowledge Base (Module 08, October 2026)

## What this is

A keyword retrieval (BM25) knowledge base over 12 Kubernetes documentation pages (47,121 words, CC BY 4.0), built to compare two ways of chunking: fixed 200 word chunks versus splitting on the page's own headings. I wrote 24 evaluation questions and saved them (timestamped) before writing any indexing code: 20 answerable, including plain language and list questions, plus 4 whose answers are not in the collection at all. I also planted one stale page, the old PodSecurityPolicy doc that was removed in Kubernetes 1.25, to see if it would beat the current page.

## Results

| Approach | Chunks | Answered from top 3 (read by hand) |
|---|---|---|
| Fixed 200 words | 240 | 14 of 20, plus 1 partial |
| Fixed 200, 50 word overlap | 312 | not judged (worse on auto check) |
| Structural (headings) | 305 | 15 of 20 |

* Fixed chunks cut sections in half (the default Job backoff limit landed at the end of one chunk while the next chunk got retrieved).
* Structural chunks created tiny "What's next" link lists that crowded the top 3 for 3 questions.
* **The stale page beat the current one.** Real company knowledge bases are full of superseded docs, and keyword search has no idea which is current.
* The biggest problems weren't chunking. They were wording mismatches and stale content.

## Files

* knowledge_base_report.pdf: the report, with every question, every failure, and its cause

## Reflection

Writing the questions first was the best decision in the lab, because it stopped me from tuning toward questions I knew would pass. The biggest gap: embeddings download from Hugging Face, which was blocked in my workspace, so I never tested meaning based search, which is the obvious fix for most of my failures. Twenty answerable questions is also small; one flip moves a score by 5 points, so "15 versus 14" is not a real difference.

Claude wrote the questions, built the index, and judged the results. Next time I'd write the questions myself, because the questions define what "good" means, and that's the part I should own.
