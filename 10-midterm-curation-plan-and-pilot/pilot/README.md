# One Fit Record pilot (ITAI 3375 midterm, Akinbobola Akinpelu)

This pilot tests the riskiest assumption in my plan: that the renter's fit tag (small / fit / large) is trustworthy enough to decide which styles get a "runs small" or "runs large" note.

## What you need

- Python 3.9 or newer, with pandas and numpy (`pip install pandas numpy`)
- The Rent the Runway file `renttherunway_final_data.json` (about 123 MB). It is not included here. Get it from one of these:
  - UCSD McAuley Lab: https://mcauleylab.ucsd.edu/public_datasets/data/renttherunway/renttherunway_final_data.json.gz (unzip it first)
  - The mirror I used: https://media.githubusercontent.com/media/hkbuttar/Machine-Learning-Final-Project/main/Data/Raw/renttherunway_final_data.json

The pilot checks the file's SHA256 against
`015dd071b6752f44c515ce235242753cce1043d40c2c6e965b24ae768734e7d6`
and logs a failure if it doesn't match.

## How to run

```
python fit_pilot.py --data path/to/renttherunway_final_data.json --out output
```

It takes about 48 seconds on my run and writes everything into `output/`.

To redraw the 100 reviews I read by hand (seed 3375):

```
python draw_hand_sample.py --data path/to/renttherunway_final_data.json
```

That writes `hand_sample.csv` with review text, for reading only. Delete it afterward. My verdicts for those 100 rows are in `hand_check_results.csv`.

## What's in output/

| File | What it is |
|---|---|
| `run_log.json` | Every step with its counts, plus any failures |
| `curated_2017.csv` | 65,534 usable 2017 reviews. No review text, renter ID replaced with a salted hash, measurements as numbers |
| `quarantine_2017.csv` | 2,337 rows set aside, each with a reason code |
| `style_fit_notes.csv` | The decision for each of 913 styles, with stability and the usual size check |
| `label_vs_text.csv` | Fit tag vs what the keyword rule read in the text |
| `removed_by_size_band.csv` | How much my filters removed from each size band |

## Results from my run

- 2,337 of 67,871 rows quarantined: 1,598 staff written, 666 under 3 words, 73 exact duplicates, 4 repeat renter and style
- 913 styles with 20 or more usable reviews: 167 runs small, 101 runs large, 645 no note
- 171 of the 268 notes held in at least 80% of 200 resamples
- 241 of 268 notes agree with the size repeat renters actually wore compared to their usual size
- 34 notes would change if staff reviews were left in

## What didn't work

- The keyword rule that compares the tag to the text was right only 7 times out of 50 in my hand check. It flags reviews for a person and removes nothing.
- My first version removed flagged reviews, which changed 115 notes. Almost all of that was the rule's own mistakes.
- Staff written reviews were only found during the hand check, so they weren't in the first run.
- 97 of 268 notes aren't stable yet.
- The UCSD download was blocked from my workspace, so I used the GitHub mirror above.

## AI use

Claude (an AI tool made by Anthropic) wrote and ran this code and made the hand check verdicts.
