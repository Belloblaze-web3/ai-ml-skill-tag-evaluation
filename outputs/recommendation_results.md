# Implemented recommendations

The three follow-up recommendations are now implemented and checked into the repository.

## 1. Constrain tags to the approved vocabulary

`src/evaluate_tags.py` applies explicit mention matching, the approved vocabulary, and the documented alias map. Tags that are not grounded in the description are labeled wrong instead of being accepted because they sound plausible.

## 2. Separate required and preferred skills

The evaluator classifies skills mentioned in `bonus`, `plus`, and `nice to have` contexts as preferred. It reports required and preferred miss rates separately. A role-stratified review file covers one description from each of the ten job families in `outputs/holdout_review.csv`.

## 3. Add repeatable regression checks

`src/validate_outputs.py` checks row coverage, duplicate IDs, missing values, vocabulary size, label arithmetic, summary arithmetic, and reproducibility. The method comparison script records the effect of normalization and vocabulary constraints against the raw model-tag baseline.

| Method | Right tags | Wrong tags | Precision | Recall |
|---|---:|---:|---:|---:|
| Raw model tags | 154 / 200 | 46 / 200 | 77.0% | 67.5% |
| Normalized + vocabulary-constrained | 172 / 200 | 28 / 200 | 86.0% | 75.4% |

The constrained method improves precision by 9.0 percentage points and recall by 7.9 percentage points on this dataset. The comparison is a diagnostic for this synthetic sample, not a claim about performance on unseen production data.
