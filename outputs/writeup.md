# Skill-tag quality check

## Check

I evaluated all 50 job descriptions against the **54-skill approved vocabulary**. A model tag is **right** if it maps to an approved skill explicitly requested in the description. It is **wrong** if it is outside the vocabulary or unsupported by the description. A skill is **missing** if it is explicitly mentioned but absent from the model tags.

I treated `bonus`, `plus`, and `nice to have` as **preferred**, not required, and reported both categories separately. I normalized these aliases before comparison: `Excel` → `Microsoft Excel`; `JS` → `JavaScript`; `Node` → `Node.js`; `API` → `REST APIs`; `Postgres` → `PostgreSQL`; `ML` → `Machine Learning`; `Social Media` → `Social Media Marketing`; and `Financial Modeling` → `Financial Modelling`. Compound skills such as `User Research` were matched as one skill, not also as the shorter `Research`.

## Results

All 50 descriptions were evaluated. There were 200 predicted tag instances: **172 right and 28 wrong**, giving **86.0% tag precision**. I identified 228 applicable skill instances: **56 were missed**, giving **75.4% skill recall** and a **24.6% missed-skill rate**. Required skills had 178 instances, with 26 missed (**14.6%**). Preferred skills had 50 instances, with 30 missed (**60.0%**).

| Measure | Count | Rate |
|---|---:|---:|
| Right predicted tags | 172 / 200 | 86.0% precision |
| Wrong predicted tags | 28 / 200 | 14.0% |
| Missing skills | 56 / 228 | 24.6% |
| Required skills missed | 26 / 178 | 14.6% |
| Preferred skills missed | 30 / 50 | 60.0% |

## Three failure patterns

1. **Unsupported or irrelevant tags:** the model adds plausible but ungrounded skills, including `Teamwork` in JD001, `Kubernetes` in JD007, `Blockchain` in JD018, and `Leadership`/`SAP` in JD040.

2. **Missed required skills:** it omits skills marked required or used every day, including `React` in JD002, `Git` in JD003, `Machine Learning` and `Pandas` in JD008, and `Docker`, `PostgreSQL`, and `REST APIs` in JD013.

3. **Preferred-skill omissions:** optional skills are often dropped, including `Prototyping` in JD006, `Zendesk` in JD009, `Social Media Marketing` in JD015, and `HR Operations` in JD020. Preferred misses account for 30 of 56 total misses.

## First fix and validation

I would first implement a **two-pass, vocabulary-constrained extractor**. Pass one finds approved skills using exact matches and the alias dictionary; pass two classifies each mention as required or preferred from its surrounding sentence. Any tag without a grounded mention is rejected. I would test the change on a manually reviewed holdout set and compare precision, overall recall, required-skill recall, and preferred-skill recall with this baseline. Success means precision stays at or above 86.0% while recall improves, especially the 60.0% preferred-skill miss rate.

## Tool disclosure

A Python script generated the labels and calculations. I reviewed the outputs, corrected alias and overlapping-skill handling, and wrote this summary and failure analysis.
