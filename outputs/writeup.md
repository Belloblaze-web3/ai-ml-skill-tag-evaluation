# Skill-tag quality check

## Check used

I evaluated all 50 job descriptions against the 55-skill approved vocabulary. A model tag is **right** when it maps to a skill explicitly requested in the description; it is **wrong** when it is outside the approved list or is not mentioned in the description. A skill is **missing** when it is explicitly mentioned in the description but absent from the model tags. I counted required skills and preferred skills separately: “bonus,” “plus,” and “nice to have” language marks a skill as preferred, not required. Synonyms and abbreviations were normalized before comparison: `Excel` → `Microsoft Excel`, `JS` → `JavaScript`, `Node` → `Node.js`, `API` → `REST APIs`, `Postgres` → `PostgreSQL`, `ML` → `Machine Learning`, `Social Media` → `Social Media Marketing`, and US spelling `Financial Modeling` → `Financial Modelling`. Compound skills such as `User Research` were matched as a single skill rather than also counting the shorter `Research`.

## Results

There were 200 predicted tag instances. **172 were right and 28 were wrong**, giving **86.0% tag precision**. Across the descriptions, 228 applicable skill instances were identified; **56 were missed**, giving **75.4% skill recall** and a **24.6% overall missed-skill rate**. Required skills had 178 instances, of which 26 were missed (**14.6% required-skill miss rate**). Preferred skills had 50 instances, of which 30 were missed (**60.0% preferred-skill miss rate**).

| Measure | Count | Rate |
|---|---:|---:|
| Right predicted tags | 172 | 86.0% of predicted tags |
| Wrong predicted tags | 28 | 14.0% of predicted tags |
| Applicable skills found in descriptions | 228 | 100% denominator |
| Missing skills | 56 | 24.6% of applicable skills |
| Required skills missed | 26 / 178 | 14.6% |
| Preferred skills missed | 30 / 50 | 60.0% |

## Three failure patterns

1. **Out-of-vocabulary or irrelevant tags (28 wrong tags).** The model sometimes adds plausible-sounding but unsupported skills. Examples include `Teamwork` for JD001, `Kubernetes` for JD007, `Blockchain` for JD018, and `Leadership`/`SAP` for JD040. These tags can send candidates toward unsuitable roles.

2. **Missed required skills.** The model frequently omits skills stated as required or used every day. Examples include `React` in JD002, `Git` in JD003, `Machine Learning` and `Pandas` in JD008, and `Docker`, `PostgreSQL`, and `REST APIs` in JD013. This failure hides relevant roles from qualified candidates.

3. **Weak handling of preferred skills and contextual wording.** Optional skills are especially likely to be dropped: `Prototyping` in JD006, `Zendesk` in JD009, `Social Media Marketing` in JD015, and `HR Operations` in JD020. The model appears to prioritize the main required list without retaining the complete set of explicitly mentioned skills. Preferred-skill misses account for 30 of the 56 total misses.

## First fix and validation

I would first replace unconstrained tagging with a **two-pass, vocabulary-constrained extractor**. Pass one identifies exact approved skills plus an alias dictionary; pass two classifies each mention as required or preferred using the surrounding sentence. Any output not grounded in a matched mention is rejected. I would validate the fix on a manually reviewed holdout set, comparing tag precision, overall recall, required-skill recall, and preferred-skill recall against this baseline. The fix is successful only if precision does not fall below 86.0% and recall improves, especially the 60.0% preferred-skill miss rate.

## Files

- `tag_labels.csv` contains the per-description right, wrong, and missing labels.
- `evaluate_tags.py` contains the reproducible evaluation code.
- `summary.json` contains the machine-readable counts and rates.
