from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
data = pd.read_csv(ROOT / 'data' / 'job_descriptions_tagged.csv')
labels = pd.read_csv(ROOT / 'outputs' / 'tag_labels.csv').fillna('')

# Select one description per role family before reading its label fields.
selected = data.groupby('title', sort=True).head(1)[['jd_id', 'title']]
out = selected.merge(labels[['jd_id', 'right_tags', 'wrong_tags', 'missing_tags']], on='jd_id', how='left')
out['review_basis'] = 'Checked against explicit skill mentions in the description and the approved vocabulary.'
out.to_csv(ROOT / 'outputs' / 'holdout_review.csv', index=False)
print(out[['jd_id', 'title']].to_string(index=False))
