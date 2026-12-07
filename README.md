# Data Curation Portfolio

**Akinbobola Akinpelu** · Bachelor of Applied Technology in AI and Robotics, Houston City College · Fall 2026

This repository is my portfolio from ITAI 3375, *Curating Data for AI Optimization*, a 16 module course on deciding which data an AI system should be built on, documenting it, checking its quality, and governing it. Every folder is one piece of work: a real dataset or a realistic business problem, the question I had to answer, what I found, and what I would do differently.

You don't need to have taken the course to read any of it. Each folder starts with a plain description and ends with a short reflection.

## Where to start

| If you have | Read this |
|---|---|
| 5 minutes | [18, the final project](18-final-project-size-aware-fit-notes/) (a curated dataset with full documentation) |
| 15 minutes | Add [08, the quality audit](08-quality-audit-sephora-reviews/) and [15, the governance plan](15-governance-and-compliance-plan/) |
| An interest in licensing and data rights | [05](05-license-trail-investigation/), [06](06-repository-comparison/), [11](11-instruction-dataset-audit-alpaca/) |
| An interest in building pipelines | [09](09-extraction-pipeline-job-files/), [10](10-midterm-curation-plan-and-pilot/), [12](12-rag-knowledge-base-evaluation/) |
| An interest in the business side | [16](16-cost-model-and-business-case/), [17](17-budget-reduction-memo/) |

Then read [REFLECTION.md](REFLECTION.md), my honest look back at the whole term.

## How the work connects

The term has two threads.

**Thread 1, a beauty review dataset (folders 04 to 08).** I picked a popular Kaggle dataset of Sephora skincare reviews and spent five pieces of work on it: valuing it, tracing its license, comparing it with alternatives, writing its data sheet, and auditing its quality. The license trace (folder 05) showed the license label probably wasn't valid, so I stopped building on it.

**Thread 2, clothing fit data (folders 10, 13, 14, 16, 17, 18).** I moved to clothing reviews where renters say whether an item ran small or large. That became my labeling design, synthetic data test, business case, midterm pilot, and final curated dataset. It connects to my job: I supervise a retail stockroom, and wrong size returns are something I handle every week.

The other folders are standalone exercises on job markets, FAIR principles, an LLM training dataset, a RAG knowledge base, and AI governance.

## Map of the portfolio

Numbers are just reading order (roughly the order I did the work). Each folder README names the original course item.

| Folder | What it is | Main output | When |
|---|---|---|---|
| [01-job-market-profile](01-job-market-profile/) | Five live job postings where curation hides under other titles, mapped to skills and gaps | Report | Aug |
| [02-curation-in-live-game-economies](02-curation-in-live-game-economies/) | Where curation decisions happen inside an online game's economy and anti cheat system | Essay | Aug |
| [03-fair-without-open-memo](03-fair-without-open-memo/) | Memo showing closed HR records can still follow FAIR principles | Memo | Sep |
| [04-dataset-asset-assessment](04-dataset-asset-assessment/) | Is a public skincare review dataset worth using for a buying decision? | Assessment | Sep |
| [05-license-trail-investigation](05-license-trail-investigation/) | Tracing whether a dataset's CC BY 4.0 label is actually valid | License trail record | Sep |
| [06-repository-comparison](06-repository-comparison/) | Kaggle vs. an academic release vs. a paid data vendor, scored on five checks | Comparison and recommendation | Sep |
| [07-data-sheet-sephora-reviews](07-data-sheet-sephora-reviews/) | A complete data sheet written for a stranger two years from now | Data sheet | Sep |
| [08-quality-audit-sephora-reviews](08-quality-audit-sephora-reviews/) | Seven quality dimensions and four equity checks on 5,000 reviews | Audit report and notebook | Sep |
| [09-extraction-pipeline-job-files](09-extraction-pipeline-job-files/) | Turning a messy folder of my own job application files into queryable tables | Pipeline, notebook, CSV | Oct |
| [10-midterm-curation-plan-and-pilot](10-midterm-curation-plan-and-pilot/) | Curation plan plus a working pilot on 67,871 clothing fit reviews | Plan, slides, code, outputs | Oct |
| [11-instruction-dataset-audit-alpaca](11-instruction-dataset-audit-alpaca/) | Should a company fine tune a product on the Stanford Alpaca dataset? | Audit and decision | Oct |
| [12-rag-knowledge-base-evaluation](12-rag-knowledge-base-evaluation/) | A small Kubernetes knowledge base, two chunking methods, tested on questions written first | Evaluation report | Oct |
| [13-labeling-pipeline-design](13-labeling-pipeline-design/) | Annotation guideline, platform choice, quality checks, and cost for labeling fit reviews | Design and cost sheet | Oct |
| [14-synthetic-data-evaluation](14-synthetic-data-evaluation/) | 100 synthetic reviews to fill a gap for customers 65 and over, and why I rejected them | Report and dataset | Oct |
| [15-governance-and-compliance-plan](15-governance-and-compliance-plan/) | Governance plan for an AI scheduling tool where the data includes minors | Governance plan | Nov |
| [16-cost-model-and-business-case](16-cost-model-and-business-case/) | A one page funding request backed by a cost model | Memo and spreadsheet | Nov |
| [17-budget-reduction-memo](17-budget-reduction-memo/) | Cutting a quality budget in half, and naming the risk we'd accept | Memo | Nov |
| [18-final-project-size-aware-fit-notes](18-final-project-size-aware-fit-notes/) | Curated dataset of fit notes per style and size band, with data sheet, governance plan, validation record | Dataset and docs | Dec |

## What's in every folder

* **README.md**: what the work is, the question it answers, key numbers, the files, and a reflection on what was hard and what I'd change.
* **The original deliverable** as I submitted it (PDF, plus notebooks, spreadsheets, or CSVs where I built them). I only renamed files so the names make sense to someone outside the class.

## How I used AI tools

I used Claude (Anthropic) throughout the term, mostly for writing code and, in several labs, for making the hand check verdicts on samples. Every report that used it says so in a limitations section, and the folder READMEs repeat it. The project decisions and recommendations are mine. I write about what this cost me in [REFLECTION.md](REFLECTION.md).

## What isn't here, and why

* **A vendor due diligence question set.** The portfolio instructions mention one from "Assignment 09," but no Assignment 09 was posted in my section of the course, so I don't have that artifact. The closest work is [06](06-repository-comparison/), where I vetted a paid data vendor's contract and found it pushes the legal risk onto the buyer, and [13](13-labeling-pipeline-design/), where I chose a labeling platform.
* **No Lab 10.** Module 10 was the midterm project ([folder 10](10-midterm-curation-plan-and-pilot/)).
* **Raw datasets.** I don't republish other people's data. Several of these datasets have unclear licenses (that's the point of folder 05), and some are hundreds of megabytes. Each folder says where the source data lives.
* **Grades and instructor feedback.**

## Contact

Akinbobola Akinpelu · [github.com/bobby-vc](https://github.com/bobby-vc) · bobbyak2340@gmail.com
