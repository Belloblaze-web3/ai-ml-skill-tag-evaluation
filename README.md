# AI & Machine Learning Job-Skill Tag Evaluation

A reproducible evaluation of model-generated skill tags for 50 synthetic job descriptions. The project measures tag precision, skill recall, missed required skills, missed preferred skills, and recurring model failure patterns.

## Executive summary

The evaluation found that the model produces generally relevant tags but misses a meaningful number of skills, especially optional skills explicitly listed in job descriptions.

| Metric | Result |
|---|---:|
| Correct predicted tags | 172 / 200 |
| Tag precision | **86.0%** |
| Applicable skill instances | 228 |
| Missing skill instances | 56 |
| Overall skill recall | **75.4%** |
| Required-skill miss rate | **14.6%** |
| Preferred-skill miss rate | **60.0%** |

The recommended first improvement is a two-pass, vocabulary-constrained extractor that normalizes aliases, grounds every tag in an explicit text mention, and separately classifies required versus preferred skills.

The three follow-up recommendations are implemented: vocabulary-constrained tagging, separate required/preferred handling with a role-stratified holdout review set, and automated regression checks comparing the improved method with the raw model-tag baseline. The improved method increases precision from 77.0% to 86.0% and recall from 67.5% to 75.4% on this synthetic dataset.

## Tagged-skill distribution

The chart below shows how frequently each normalized model tag appears across the 50 job descriptions. `Microsoft Excel` and `Python` are the most frequent tags, while unsupported tags such as `Leadership`, `SAP`, `Kubernetes`, and `Blockchain` are also visible in the distribution.

![Distribution of model-tagged skills across 50 job descriptions](outputs/tagged_skill_distribution.png)

## Evaluation approach

A predicted tag is labeled **right** when it maps to a skill explicitly mentioned in the job description and belongs to the approved vocabulary. It is labeled **wrong** when it is outside the approved vocabulary or is not supported by the description. A skill is labeled **missing** when it is explicitly mentioned but absent from the model output.

The evaluator distinguishes required and preferred skills. Wording such as `bonus`, `plus`, and `nice to have` marks a skill as preferred rather than required. The evaluation also normalizes common aliases and spelling variants:

- `Excel` → `Microsoft Excel`
- `JS` → `JavaScript`
- `Node` → `Node.js`
- `API` → `REST APIs`
- `Postgres` → `PostgreSQL`
- `ML` → `Machine Learning`
- `Social Media` → `Social Media Marketing`
- `Financial Modeling` → `Financial Modelling`

Overlapping skills are handled conservatively; for example, `User Research` is treated as one skill rather than also counting the shorter `Research`.

## Main failure patterns

1. **Unsupported or irrelevant tags:** plausible-sounding skills such as `Kubernetes`, `Blockchain`, `Leadership`, `SAP`, and `Teamwork` are sometimes added without evidence in the description.
2. **Missed required skills:** the model omits required or everyday-use skills such as `React`, `Git`, `Docker`, `PostgreSQL`, and `REST APIs`.
3. **Weak preferred-skill handling:** optional skills are frequently dropped, including `Zendesk`, `Prototyping`, `Social Media Marketing`, and `HR Operations`.

## Repository structure

```text
.
├── README.md
├── requirements.txt
├── data/
│   ├── job_descriptions_tagged.csv
│   └── skill_list.csv
├── outputs/
│   ├── tagged_skill_distribution.png
│   ├── data_quality_audit.md
│   ├── holdout_review.csv
│   ├── method_comparison.csv
│   ├── recommendation_results.md
│   ├── submission_note.md
│   ├── tag_labels.csv
│   ├── summary.json
│   ├── writeup.md
│   ├── writeup.pdf
│   └── tag_evaluation_submission.zip
└── src/
    ├── evaluate_tags.py
    ├── compare_methods.py
    ├── create_holdout.py
    ├── plot_tag_distribution.py
    └── validate_outputs.py
```

## Reproduce the analysis

Requires Python 3. Install the dependencies with:

```bash
pip install -r requirements.txt
python src/evaluate_tags.py
python src/plot_tag_distribution.py
python src/validate_outputs.py
```

The evaluator reads the two files in `data/` and writes the labels and summary to `outputs/`. The checked-in `outputs/` directory contains the final run used for the submission.

## Outputs

- `outputs/tag_labels.csv` — one row per job description with right, wrong, and missing tags
- `outputs/tagged_skill_distribution.png` — chart of normalized tag frequency across job descriptions
- `outputs/data_quality_audit.md` — professional data-quality and reproducibility audit
- `outputs/holdout_review.csv` — role-stratified review set with one description per job family
- `outputs/method_comparison.csv` — raw-tag baseline versus normalized constrained method
- `outputs/recommendation_results.md` — implementation record for the three follow-up recommendations
- `outputs/summary.json` — machine-readable metrics and counts
- `outputs/writeup.pdf` — concise submission-ready report
- `outputs/writeup.md` — editable Markdown version of the report
- `outputs/submission_note.md` — note for the reviewing team with run instructions and tool disclosure
- `outputs/tag_evaluation_submission.zip` — packaged submission bundle

## Data note

The dataset and vocabulary are synthetic materials supplied for this evaluation exercise. No real personal data is included. The repository intentionally excludes personal names, colleges, photographs, and unrelated account information.

## License

This repository is provided for evaluation and educational purposes. The synthetic source data is included only to make the analysis reproducible.
