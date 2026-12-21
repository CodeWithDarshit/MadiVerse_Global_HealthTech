# Computational Experiments

Every experiment should be independently understandable and repeatable.

## Directory convention
`experiments/<domain>/<experiment-slug>/`

Recommended files:
- `README.md` — question, method, environment and instructions
- `src/` — implementation
- `tests/` — automated tests
- `configs/` — non-secret configuration
- `results/` — generated outputs that are small and permitted to share
- `experiments.md` — run log and observations

## Record
Python and package versions, OS, hardware, random seeds, dataset version and license, preprocessing, train/validation/test split, metrics, baselines, uncertainty and known limitations.

## Rules
- Separate training, validation and test data.
- Avoid data leakage.
- Compare against a simple baseline.
- Include error analysis, not only aggregate scores.
- Do not upload private, identifiable or restricted data.
- Do not describe an unexecuted script as a successful experiment.

Large datasets and model weights should not be committed without checking license, size and provenance.
