from pathlib import Path
import json
import subprocess
import sys
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
data = pd.read_csv(ROOT / 'data' / 'job_descriptions_tagged.csv')
skills = pd.read_csv(ROOT / 'data' / 'skill_list.csv')['skill'].dropna().tolist()
labels = pd.read_csv(ROOT / 'outputs' / 'tag_labels.csv').fillna('')
summary = json.loads((ROOT / 'outputs' / 'summary.json').read_text())
holdout = pd.read_csv(ROOT / 'outputs' / 'holdout_review.csv').fillna('')
comparison = pd.read_csv(ROOT / 'outputs' / 'method_comparison.csv')

assert data.shape == (50, 5), data.shape
assert data.jd_id.is_unique
assert not data.duplicated().any()
assert not data.isna().any().any()
assert len(skills) == 54 and len(skills) == len(set(skills))
assert labels.shape[0] == 50
assert labels.jd_id.is_unique
assert set(labels.jd_id) == set(data.jd_id)
assert not labels.isna().any().any()
assert (labels.model_tag_count == labels.right_count + labels.wrong_count).all()
assert labels.model_tag_count.sum() == summary['predicted_tag_instances']
assert labels.right_count.sum() == summary['right_tag_instances']
assert labels.wrong_count.sum() == summary['wrong_tag_instances']
assert labels.missing_count.sum() == summary['missing_skill_instances']
assert summary['predicted_tag_instances'] == summary['right_tag_instances'] + summary['wrong_tag_instances']
assert summary['applicable_skill_instances'] == summary['right_tag_instances'] + summary['missing_skill_instances']
assert holdout.shape[0] == 10
assert holdout.jd_id.is_unique
assert holdout.title.nunique() == 10
assert set(holdout.jd_id).issubset(set(data.jd_id))
assert set(comparison.method) == {'Raw model tags', 'Normalized + vocabulary-constrained'}
raw = comparison.loc[comparison.method == 'Raw model tags'].iloc[0]
constrained = comparison.loc[comparison.method == 'Normalized + vocabulary-constrained'].iloc[0]
assert constrained.precision > raw.precision
assert constrained.recall > raw.recall

# Re-run the evaluator and ensure the committed summary is reproducible.
result = subprocess.run([sys.executable, str(ROOT / 'src' / 'evaluate_tags.py')], capture_output=True, text=True, check=True)
rerun = json.loads(result.stdout.split('\n\nRows with errors:')[0])
assert rerun == summary

print('PASS: 50 descriptions, 54 skills, 50 labels, holdout coverage, method improvement, consistent metrics, reproducible outputs')
