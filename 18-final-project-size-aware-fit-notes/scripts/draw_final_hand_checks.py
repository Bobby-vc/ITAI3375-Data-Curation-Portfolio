"""Redraws the three final project hand check samples (seed 3375). Writes hand_samples_text.csv for reading only; delete after."""
import re, pandas as pd, numpy as np
STAFF_RE = re.compile(r'stylist review|rtr team review|team review|rtr stylist|staff review', re.I)
r = pd.read_json('data/renttherunway_final_data.json', lines=True, dtype=False); r.insert(0, 'source_row', np.arange(len(r)))
r['year'] = pd.to_datetime(r.review_date, errors='coerce').dt.year
staff = r.review_summary.fillna('').str.contains(STAFF_RE) | r.review_text.fillna('').str.match(STAFF_RE)
content = [c for c in r.columns if c != 'source_row']
usable = r.year.eq(2016) & ~staff & ~r.duplicated(subset=content) & (r.review_text.fillna('').str.split().str.len() >= 3)
a = r[usable].sample(50, random_state=3375).assign(check='final_2016_random', source_file='renttherunway_final_data.json')
b = r[r.year.isin([2016, 2017]) & staff].sample(20, random_state=3375).assign(check='final_staff_filter', source_file='renttherunway_final_data.json')
m = pd.read_json('data/modcloth_final_data.json', lines=True, dtype=False); m.insert(0, 'source_row', np.arange(len(m)))
c = m[m.review_text.fillna('').str.split().str.len() >= 3].sample(30, random_state=3375).assign(check='final_modcloth_random', source_file='modcloth_final_data.json')
out = pd.concat([x[['check', 'source_file', 'source_row', 'fit', 'review_summary', 'review_text']] for x in (a, b, c)])
out.to_csv('hand_samples_text.csv', index=False)
print(len(out))
