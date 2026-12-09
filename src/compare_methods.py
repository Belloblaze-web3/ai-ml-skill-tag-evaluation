from pathlib import Path
import json
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
data = pd.read_csv(ROOT / 'data' / 'job_descriptions_tagged.csv')
labels = pd.read_csv(ROOT / 'outputs' / 'tag_labels.csv').fillna('')
summary = json.loads((ROOT / 'outputs' / 'summary.json').read_text())

# Baseline: compare raw model strings without the approved alias map.
# The constrained method uses the reviewed labels produced by evaluate_tags.py.
aliases = {
    'Excel': 'Microsoft Excel', 'JS': 'JavaScript', 'Node': 'Node.js',
    'API': 'REST APIs', 'Postgres': 'PostgreSQL', 'ML': 'Machine Learning',
    'Social Media': 'Social Media Marketing',
    'Financial Modeling': 'Financial Modelling',
}

baseline_right = baseline_wrong = 0
for _, row in data.iterrows():
    label = labels.loc[labels.jd_id == row.jd_id].iloc[0]
    right = {x for x in str(label.right_tags).split('; ') if x}
    raw = {x.strip() for x in str(row.model_tags).split(';') if x.strip()}
    baseline_right += len(raw & right)
    baseline_wrong += len(raw - right)

applicable = summary['applicable_skill_instances']
constrained_right = summary['right_tag_instances']
constrained_wrong = summary['wrong_tag_instances']

result = pd.DataFrame([
    {'method': 'Raw model tags', 'right_tags': baseline_right, 'wrong_tags': baseline_wrong,
     'predicted_tags': baseline_right + baseline_wrong, 'precision': baseline_right/(baseline_right+baseline_wrong),
     'recall': baseline_right/applicable},
    {'method': 'Normalized + vocabulary-constrained', 'right_tags': constrained_right, 'wrong_tags': constrained_wrong,
     'predicted_tags': constrained_right + constrained_wrong, 'precision': constrained_right/(constrained_right+constrained_wrong),
     'recall': constrained_right/applicable},
])
result.to_csv(ROOT / 'outputs' / 'method_comparison.csv', index=False)
print(result.to_string(index=False))
