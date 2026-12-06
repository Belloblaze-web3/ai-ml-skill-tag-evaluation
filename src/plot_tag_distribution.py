from pathlib import Path
from collections import Counter
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / 'data' / 'job_descriptions_tagged.csv'
OUTPUT = ROOT / 'outputs' / 'tagged_skill_distribution.png'

aliases = {
    'Excel': 'Microsoft Excel',
    'JS': 'JavaScript',
    'Node': 'Node.js',
    'API': 'REST APIs',
    'Postgres': 'PostgreSQL',
    'ML': 'Machine Learning',
    'Social Media': 'Social Media Marketing',
    'Financial Modeling': 'Financial Modelling',
}

df = pd.read_csv(DATA)
counts = Counter()
for tags in df['model_tags'].fillna(''):
    for tag in str(tags).split(';'):
        tag = tag.strip()
        if tag:
            counts[aliases.get(tag, tag)] += 1

series = pd.Series(counts).sort_values(ascending=True)
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10})
fig_height = max(7, len(series) * 0.26)
fig, ax = plt.subplots(figsize=(11, fig_height), dpi=180)
colors = ['#2563EB' if value >= 5 else '#93C5FD' for value in series.values]
bars = ax.barh(series.index, series.values, color=colors, edgecolor='none')

ax.set_title('Distribution of Model-Tagged Skills Across 50 Job Descriptions', loc='left', fontsize=16, fontweight='bold', pad=16)
ax.set_xlabel('Number of job descriptions tagged with the skill', labelpad=10)
ax.set_ylabel('Normalized skill', labelpad=10)
ax.set_xlim(0, max(series.values) + 2)
ax.xaxis.grid(True, color='#E5E7EB', linewidth=0.8)
ax.set_axisbelow(True)
for spine in ['top', 'right', 'left']:
    ax.spines[spine].set_visible(False)
ax.spines['bottom'].set_color('#D1D5DB')
ax.tick_params(axis='y', length=0)

for bar, value in zip(bars, series.values):
    ax.text(value + 0.15, bar.get_y() + bar.get_height()/2, str(value), va='center', fontsize=9, color='#111827')

fig.text(0.01, 0.01, 'Source: synthetic job_descriptions_tagged.csv | Counts use the canonical skill aliases applied in the evaluation.', fontsize=8, color='#6B7280')
fig.tight_layout(rect=[0, 0.025, 1, 0.985])
fig.savefig(OUTPUT, bbox_inches='tight', facecolor='white')
print(f'Wrote {OUTPUT}')
