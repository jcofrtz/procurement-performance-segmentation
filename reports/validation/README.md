# Final Reproducibility and Validation Report

## Accepted Analytical Model

- Model: RobustScaler K-Means
- Analytical clusters: 8
- Evaluated purchase orders: 457
- Random state: 42

## Historical Validation

- Fresh-kernel acceptance audit: 59/59 checks passed.
- Historical partition agreement: ARI = 1.0000.
- Mean subsampling stability ARI: 0.9286.

## Final Submission Repository Validation

| Check | Result |
|---|---|
| Original dataset fingerprint | PASS |
| Independent fresh-kernel execution | PASS |
| Final scorecard reconciliation | PASS |
| Original notebook source preservation | PASS |

The submission notebook was successfully executed in an isolated
temporary directory using the original source dataset.

Historical reproducibility does not establish external generalizability
or guarantee operational performance.
