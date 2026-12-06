import json, re
from pathlib import Path
import pandas as pd

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'data'
OUT = ROOT / 'outputs'
OUT.mkdir(exist_ok=True)

jds = pd.read_csv(BASE/'job_descriptions_tagged.csv')
skills = pd.read_csv(BASE/'skill_list.csv')['skill'].dropna().tolist()

# Dataset-specific spelling/abbreviation normalization to the approved vocabulary.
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

def canon(x):
    x = x.strip()
    return aliases.get(x, x)

# Longest-first prevents partial matches (e.g. Java inside JavaScript).
patterns = {}
for skill in sorted(skills, key=len, reverse=True):
    if skill == 'Node.js':
        pat = r'(?i)\bNode(?:\.js)?\b'
    elif skill == 'REST APIs':
        pat = r'(?i)\bREST APIs?\b|\bAPIs?\b'
    elif skill == 'Microsoft Excel':
        pat = r'(?i)\bMicrosoft Excel\b|(?<![A-Za-z])Excel\b'
    elif skill == 'Financial Modelling':
        pat = r'(?i)\bFinancial Modell?ing\b'
    elif skill == 'PostgreSQL':
        pat = r'(?i)\bPostgreSQL\b|\bPostgres\b'
    elif skill == 'Power BI':
        pat = r'(?i)\bPower BI\b'
    elif skill == 'Social Media Marketing':
        pat = r'(?i)\bSocial Media Marketing\b|\bSocial Media\b'
    elif skill == 'Machine Learning':
        pat = r'(?i)\bMachine Learning\b|(?<![A-Za-z])ML\b'
    else:
        pat = r'(?i)(?<![A-Za-z0-9])' + re.escape(skill) + r'(?![A-Za-z0-9])'
    patterns[skill] = re.compile(pat)

def sentences(text):
    return re.split(r'(?<=[.!?])\s+', text)

def extract_mentions(text):
    found, preferred = set(), set()
    for sent in sentences(text):
        hits = []
        for skill, pat in patterns.items():
            for match in pat.finditer(sent):
                hits.append((match.start(), match.end(), skill))
        # Prefer the longest matching approved skill at any overlapping span,
        # e.g. User Research rather than the shorter Research.
        accepted = []
        for start, end, skill in sorted(hits, key=lambda x: (-(x[1]-x[0]), x[0])):
            if not any(start < e and end > s for s, e, _ in accepted):
                accepted.append((start, end, skill))
        is_preferred = bool(re.search(r'(?i)\b(bonus|plus|nice to have|not a must|not must|optional)\b', sent))
        for _, _, skill in accepted:
            found.add(skill)
            if is_preferred:
                preferred.add(skill)
    return found, preferred

rows=[]
for _, r in jds.iterrows():
    mentioned, preferred = extract_mentions(r['description'])
    model_raw = [x.strip() for x in str(r['model_tags']).split(';') if x.strip()]
    model = [canon(x) for x in model_raw]
    # Only tags in the approved vocabulary can be correct; unknown tags are wrong.
    right = sorted(set(x for x in model if x in mentioned))
    wrong = sorted(set(x for x in model if x not in mentioned or x not in skills))
    missing = sorted(mentioned - set(model))
    required_mentioned = sorted(mentioned - preferred)
    preferred_mentioned = sorted(mentioned & preferred)
    rows.append({
        'jd_id': r['jd_id'],
        'title': r['title'],
        'right_tags': '; '.join(right),
        'wrong_tags': '; '.join(wrong),
        'missing_tags': '; '.join(missing),
        'required_skills_in_jd': '; '.join(required_mentioned),
        'preferred_skills_in_jd': '; '.join(preferred_mentioned),
        'model_tag_count': len(model),
        'right_count': len(right),
        'wrong_count': len(wrong),
        'missing_count': len(missing),
        'required_count': len(required_mentioned),
        'preferred_count': len(preferred_mentioned),
    })

labels = pd.DataFrame(rows)
labels.to_csv(OUT/'tag_labels.csv', index=False)

# Tag-level metrics: precision = right / all predicted; recall = right / all applicable skills.
right = int(labels.right_count.sum())
wrong = int(labels.wrong_count.sum())
missing = int(labels.missing_count.sum())
applicable = right + missing
required_total = int(labels.required_count.sum())
required_missing = int(sum(len([x for x in str(v).split('; ') if x]) for v in labels.missing_tags))
# Required missing requires set intersection per row, so calculate directly from labels and descriptions.
required_missing = 0
preferred_missing = 0
for _, r in jds.iterrows():
    mentioned, preferred = extract_mentions(r['description'])
    predicted = {canon(x) for x in str(r['model_tags']).split(';') if x.strip()}
    required_missing += len((mentioned - preferred) - predicted)
    preferred_missing += len(preferred - predicted)

summary = {
    'descriptions': len(labels),
    'predicted_tag_instances': right + wrong,
    'right_tag_instances': right,
    'wrong_tag_instances': wrong,
    'applicable_skill_instances': applicable,
    'missing_skill_instances': missing,
    'tag_precision': right/(right+wrong) if right+wrong else None,
    'skill_recall': right/applicable if applicable else None,
    'wrong_tag_rate': wrong/(right+wrong) if right+wrong else None,
    'missed_skill_rate': missing/applicable if applicable else None,
    'required_skill_instances': required_total,
    'required_missing_instances': required_missing,
    'required_missed_skill_rate': required_missing/required_total if required_total else None,
    'preferred_skill_instances': int(labels.preferred_count.sum()),
    'preferred_missing_instances': preferred_missing,
    'preferred_missed_skill_rate': preferred_missing/int(labels.preferred_count.sum()) if int(labels.preferred_count.sum()) else None,
}
(OUT/'summary.json').write_text(json.dumps(summary, indent=2))
print(json.dumps(summary, indent=2))
print('\nRows with errors:')
print(labels[labels.wrong_count+labels.missing_count>0][['jd_id','right_tags','wrong_tags','missing_tags']].to_string(index=False))
