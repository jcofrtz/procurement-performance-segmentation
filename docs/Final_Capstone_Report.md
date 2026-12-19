# Procurement Performance Segmentation and Data Quality Analysis

**Author:** Jaco Fritz Rosellon  
**Programme:** Postgraduate Diploma in AI & ML

## Executive Summary

This project develops a reproducible machine learning framework for
purchase-order performance segmentation and supplier development.

Of the 777 purchase orders analyzed, 457 qualified for performance
evaluation. RobustScaler K-Means with eight clusters was selected,
with the analytical profiles consolidated into three operational
strategies.

The framework supports targeted resource allocation while retaining
mandatory compliance checks, data-quality safeguards and human review.

## 1. Problem Understanding

The project addresses the identification of procurement transactions
requiring improvement and the selection of appropriate interventions.

Unsupervised clustering was selected because predefined performance
labels were unavailable.

The primary analytical evaluation metric is the Silhouette Score,
supported by cluster stability and interpretability. Business indicators
include quality, delivery lead time, negotiated savings and compliance.

Purchase orders are the unit of analysis. Supplier-level recommendations
are derived by consolidating transaction-level findings.

## 2. Dataset and Data Preparation

The Kaggle Procurement KPI Analysis Dataset contains 777 purchase
orders, five suppliers, five item categories and 11 original variables.

Data assessment identified missing values, inconsistent records and
invalid performance outcomes. Only 457 orders qualified for clustering,
representing 58.82% of the portfolio.

Three continuous features were selected:

- Recorded delivery lead time.
- Defect rate.
- Negotiated savings percentage.

Compliance was maintained as an independent governance requirement
rather than a clustering feature.

RobustScaler was selected for scaling. Principal component analysis
supported visualization.

## 3. Model Development and Evaluation

K-Means, Hierarchical Clustering, DBSCAN, Gaussian Mixture Models and
KPI-based rules were investigated.

The final RobustScaler K-Means model uses eight clusters.

| Evaluation metric | Result |
|---|---:|
| Common-space Silhouette Score | 0.3277 |
| Native-space Silhouette Score | 0.3266 |
| Mean held-out silhouette | 0.3042 |
| Subsampling stability ARI | 0.9286 |
| Historical reproduction ARI | 1.0000 |

The eight-cluster solution preserves detailed combinations of
performance characteristics while maintaining practical interpretation.

The clusters are consolidated into three provisional strategies:

| Strategy | Evaluated orders |
|---|---:|
| Quality improvement | 172 |
| Lead-time or commercial optimization | 223 |
| Performance maintenance | 62 |
| Total | 457 |

The measured separation remains modest. Stability and reproducibility
do not establish predictive accuracy or external generalizability.

## 4. Explainability, Reliability and Responsible AI

Cluster centroid analysis and feature contributions support model
interpretation.

Assignment diagnostics identified 51 orders requiring additional review.

Supplier-level coverage differences indicate potential selection bias.
Traditional demographic fairness measures cannot be evaluated because
protected demographic attributes are unavailable.

The governance hierarchy prioritizes mandatory compliance review,
data-quality review, performance eligibility and assignment verification
before operational recommendations.

Across all 777 orders:

- 137 require mandatory compliance review.
- 318 require data-quality review.
- 51 require assignment review.
- 433 unique orders require at least one review.

These independent review requirements can overlap.

All recommended interventions remain subject to human verification.

## 5. Business Findings and Recommendations

The 172 quality-concern orders represent 37.64% of evaluated transactions
and account for 66.81% of observed defective-unit value exposure.

Beta Supplies and Delta Logistics account for 171 of these orders.

Recommended actions include targeted quality investigations, improved
record completeness, independent compliance reviews and coordinated
delivery and commercial improvement strategies.

Traditional KPI ranking remains valuable for prioritization, while
clustering supports the selection of suitable interventions.

### Illustrative ROI

The observed defective-unit value proxy for quality-concern orders
is 1,231,810.89 in unspecified monetary units.

An illustrative scenario assumes:

- A comparable transaction portfolio.
- A 10% reduction in defective-unit value exposure.
- A 50% conversion of exposure reduction into actual avoided costs.
- A total program cost of 50,000.

The resulting illustrative ROI is approximately 23.2%.

The estimated break-even exposure reduction is 8.12%.

These assumptions are hypothetical. The dataset does not establish
actual financial losses, implementation costs or realized savings.

A controlled 90-day pilot is recommended to validate operational
improvements, resource utilization and actual ROI.

## 6. Generative AI Integration

Generative AI supported Python development, debugging, numerical
validation and evidence-based reporting.

The reporting process validated structured numerical claims against
the accepted analytical evidence.

All 117 registered numerical claims matched the evidence, and all
15 GenAI validation checks passed.

Human review remains necessary for interpretations and recommendations.

## 7. Conclusion and Future Work

Transaction-level segmentation provides a structured approach to
identifying procurement improvement opportunities and consolidating
them into supplier strategies.

The project demonstrates historical reproducibility but does not
establish future performance or realized financial benefits.

Future work includes improving data completeness, external supplier
validation and a controlled operational pilot.

Deployment and MLOps are deferred.

## Dataset Source

[Procurement KPI Analysis Dataset, Kaggle](https://www.kaggle.com/datasets/shahriarkabir/procurement-kpi-analysis-dataset/data)

Supporting analytical evidence is available in the official notebook
and the repository's reports directory.
