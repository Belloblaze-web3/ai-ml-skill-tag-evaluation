The repository contains a complete evaluation of model-generated skill tags for all 50 synthetic job descriptions.

Run the project with Python 3 and the dependencies in `requirements.txt`:

```bash
pip install -r requirements.txt
python src/evaluate_tags.py
python src/plot_tag_distribution.py
python src/validate_outputs.py
```

The labels are in `outputs/tag_labels.csv`. The one-page report is in `outputs/writeup.pdf`. The report explains the labeling policy, synonym handling, required versus preferred skills, metric calculations, three failure patterns, and the recommended first fix.

The three follow-up recommendations are implemented. The repository now includes vocabulary-constrained tagging, a role-stratified holdout review set, and automated regression checks. The method comparison shows precision increasing from 77.0% to 86.0% and recall increasing from 67.5% to 75.4% on this synthetic dataset.

A Python script generated the labels and calculations. I reviewed the outputs, corrected alias and overlapping-skill handling, and wrote the failure analysis and report. The dataset and vocabulary are synthetic, and the repository contains no personal names, colleges, photographs, or real personal data.

With more time, I would add a manually reviewed holdout set and measure whether the proposed vocabulary-constrained extractor improves preferred-skill recall without reducing precision.
