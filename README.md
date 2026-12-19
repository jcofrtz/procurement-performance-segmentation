# Procurement Performance Segmentation and Data Quality Analysis

**Author:** Jaco Fritz Rosellon  
**Programme:** Postgraduate Diploma in AI & ML  
**Project Version:** 1.0.0

## Project Overview

This project uses unsupervised machine learning to identify purchase-order
performance patterns and consolidate them into actionable supplier
development and procurement improvement strategies.

The framework evaluates delivery lead time, defect rate and negotiated
savings. Compliance remains an independent mandatory governance requirement.

## Key Results

| Indicator | Result |
|---|---:|
| Total purchase orders | 777 |
| Performance-evaluated orders | 457 |
| Performance coverage | 58.82% |
| Analytical clusters | 8 |
| Operational strategies | 3 |
| Common-space Silhouette Score | 0.3277 |
| Subsampling stability ARI | 0.9286 |
| Historical reproduction ARI | 1.0000 |
| Quality-concern orders | 172 |
| Mandatory compliance review orders | 137 |
| Orders requiring review | 433 |

## Methodology

1. Data understanding and quality assessment.
2. Exploratory analysis and feature engineering.
3. Comparative clustering and KPI-rule evaluation.
4. RobustScaler and K-Means with eight clusters.
5. Explainability, robustness and selection bias assessment.
6. Supplier-level recommendations and governance safeguards.

## Business Application

The eight analytical clusters are consolidated into three provisional
strategies:

- Quality improvement.
- Lead-time or commercial optimization.
- Performance maintenance.

Traditional KPIs support prioritization, while clustering supports
intervention selection. Every operational recommendation requires
human verification.

The illustrative business ROI scenario is 23.2%, subject to assumed
costs, exposure reduction and realized cost avoidance. It is not a
validated financial return.

## Dataset

Source: [Procurement KPI Analysis Dataset](https://www.kaggle.com/datasets/shahriarkabir/procurement-kpi-analysis-dataset/data)

The raw dataset and record-level exports are excluded pending verification
of redistribution permissions. See `data/README.md`.

## Reproducibility

- Python 3.13.9 was used in the validated environment.
- Install the listed dependencies with `pip install -r requirements.txt`.
- Obtain the original dataset from Kaggle.
- Follow the dataset-loading instructions in the official notebook.
- Execute the notebook sequentially using a fresh kernel.

Official notebook:
[ Simplified Final Capstone Project ](notebooks/Simplified%20Final%20Capstone%20Project.ipynb)

## Responsible AI

The framework includes data-quality screening, compliance review,
assignment uncertainty diagnostics, supplier representativeness
assessment and human oversight.

Historical reproducibility does not guarantee performance on new
suppliers or establish realized business benefits.

## Generative AI

Generative AI supported Python development, debugging, validation
procedures and evidence-based reporting.

All 117 registered numerical claims matched the analytical evidence.
All 15 GenAI validation checks passed.

## Repository Structure

- `notebooks/`: Official analytical notebook.
- `data/`: Dataset provenance and download information.
- `models/`: Selected model artifacts and configuration.
- `reports/`: Analytical results and evidence.
- `genai/`: Generative AI documentation and artifacts.
- `src/`: Supporting reproducibility utilities.
- `docs/`: Project documentation.
- `presentations/`: Technical and business presentations.

## Limitations and Future Work

Further validation is required for unseen suppliers, operational
implementation and realized business value. A controlled 90-day pilot
is proposed.

Deployment and MLOps are deferred.
