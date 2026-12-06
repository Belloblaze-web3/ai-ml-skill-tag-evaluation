# Data-quality and evaluation audit

## Scope

This audit checks the supplied synthetic dataset, approved skill vocabulary, per-description labels, summary metrics, and reproducibility of the evaluation code.

## Audit results

| Check | Result |
|---|---|
| Source descriptions | PASS — 50 rows, 50 unique `jd_id` values |
| Source schema | PASS — `jd_id`, `title`, `company`, `description`, `model_tags` |
| Source completeness | PASS — no missing values or duplicate rows |
| Approved vocabulary | PASS — 54 unique skills, no duplicates |
| Label coverage | PASS — 50 rows, IDs exactly match the source dataset |
| Label completeness | PASS — no missing label fields |
| Within-row tag duplication | PASS — no duplicate model tags |
| Metric arithmetic | PASS — 172 + 28 = 200 predicted tags; 172 + 56 = 228 applicable skills |
| Reproducibility | PASS — rerunning `evaluate_tags.py` reproduces `summary.json` exactly |
| Report format | PASS — final PDF is one page |
| Personal-data check | PASS — no personal name, college, photograph, email, or real personal data in project content |

## Interpretation

The reported precision is an **instance-level tag precision**: right predicted tags divided by all predicted tag instances. The reported recall is an **instance-level skill recall**: right predicted tags divided by all explicitly mentioned applicable skill instances. Required and preferred skills are separated because the assignment explicitly asks for a policy on “nice to have” skills. The overall denominator includes both categories; the report also provides the required-only and preferred-only miss rates.

The five out-of-vocabulary model outputs are `Communication`, `Leadership`, `Problem Solving`, `Teamwork`, and `Time Management`. They are correctly treated as wrong because they do not appear in the approved vocabulary, even when they sound generally relevant to a role. The evaluation still retains them in the raw input and labels so the error is auditable.

This is not a document-level exact-match score and does not claim that a job description contains no unlisted skill. It evaluates only explicit mentions that can be mapped to the supplied vocabulary, using the documented alias rules and compound-skill handling.

## Reproduce the audit

```bash
python src/validate_outputs.py
```

The validation script uses assertions rather than visual inspection alone and fails if row counts, IDs, completeness, arithmetic, or rerun metrics do not match the committed outputs.
