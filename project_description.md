# Project Description

## Overview
- This project is organized into three parts, each with its own output folder:
  - Part 1 → output_1
  - Part 2 → output_2
  - Part 3 → output_3
- Each part reads a specific Excel dataset and produces figures, tables, and metadata used by subsequent parts.
- Python scripts live under step_1, step_2, and step_3, and drive the analysis and artifact generation.

## Datasets
- Root datasets:
  - dataset.xlsx — primary dataset used by Part 1
  - dataset_2.xlsx — dataset used by Part 2 (development and validation split inside the code)
  - dataset_2_backup.xlsx — backup copy of Part 2 dataset
  - dataset_3.xlsx — dataset used by Part 3 (leverages the final model metadata from output_2)
- Where they are:
  - [dataset.xlsx](file:///Users/jiangzixi/Downloads/TAVR/dataset.xlsx)
  - [dataset_2.xlsx](file:///Users/jiangzixi/Downloads/TAVR/dataset_2.xlsx)
  - [dataset_2_backup.xlsx](file:///Users/jiangzixi/Downloads/TAVR/dataset_2_backup.xlsx)
  - [dataset_3.xlsx](file:///Users/jiangzixi/Downloads/TAVR/dataset_3.xlsx)

## Development vs Validation Sets (Part 2)
- Definition:
  - Development and validation sets are created in-code via a stratified split (train/test) with test_size=0.30 and a fixed seed.
  - Function reference: [split_dev_val](file:///Users/jiangzixi/Downloads/TAVR/step_2/run_step2.py#L106-L109)
- Where it appears:
  - Development ROC (AUC) figure: [fig4_ROC_final_model_dev.png](file:///Users/jiangzixi/Downloads/TAVR/output_2/fig4_ROC_final_model_dev.png)
  - Validation ROC (AUC) figure: [fig4_ROC_final_model_val.png](file:///Users/jiangzixi/Downloads/TAVR/output_2/fig4_ROC_final_model_val.png)
  - Development calibration figure: [fig5_calibration_final_model_dev.png](file:///Users/jiangzixi/Downloads/TAVR/output_2/fig5_calibration_final_model_dev.png)
  - Validation calibration figure: [fig5_calibration_final_model_val.png](file:///Users/jiangzixi/Downloads/TAVR/output_2/fig5_calibration_final_model_val.png)
- Internal validation (bootstrap, Part 2):
  - Metrics JSON: [table5_internal_validation_metrics_dev.json](file:///Users/jiangzixi/Downloads/TAVR/output_2/table5_internal_validation_metrics_dev.json)
  - Contains apparent AUC, corrected AUC, calibration slope/intercept, HL statistic and Brier score.

## Adjusted Data (Imputation, Transformations, Scaling)
- Imputation:
  - Continuous variables use IterativeImputer (sample_posterior=True, initial_strategy=median).
  - Categorical variables use SimpleImputer (most_frequent) and are coerced to 0/1.
  - References: [fit_imputers](file:///Users/jiangzixi/Downloads/TAVR/step_2/run_step2.py#L111-L120), [transform_with_imputers](file:///Users/jiangzixi/Downloads/TAVR/step_2/run_step2.py#L122-L130)
- Transformations:
  - Log transforms applied for selected biomarkers (e.g., CRP, NT‑proBNP, SII, PLR); see processing near [lines ~1014-1042](file:///Users/jiangzixi/Downloads/TAVR/step_2/run_step2.py#L1014-L1042).
- Scaling:
  - StandardScaler is used for continuous variables in LASSO and final model preparation.
  - Final model metadata stores scaler means/scales for reuse in Part 3.
  - Metadata file: [final_model_meta.json](file:///Users/jiangzixi/Downloads/TAVR/output_2/final_model_meta.json)

## Python Code (Entry Points)
- Part 1 (TVT‑like model and bootstrap):
  - Script: [run_analysis.py](file:///Users/jiangzixi/Downloads/TAVR/step_1/run_analysis.py)
  - Typical usage: `python step_1/run_analysis.py <dataset.xlsx> <output_1>`
  - Produces: ROC and calibration figures, baseline tables, model comparison, bootstrap AUCs; see [output_1](file:///Users/jiangzixi/Downloads/TAVR/output_1).
- Part 2 (Feature processing, LASSO, final model, internal validation, nomogram):
  - Script: [run_step2.py](file:///Users/jiangzixi/Downloads/TAVR/step_2/run_step2.py)
  - Typical usage: `python step_2/run_step2.py <dataset_2.xlsx> <output_2>`
  - Produces:
    - LASSO plots: [fig2_LASSO_CV_curve.png](file:///Users/jiangzixi/Downloads/TAVR/output_2/fig2_LASSO_CV_curve.png), [fig3_LASSO_coeff_paths.png](file:///Users/jiangzixi/Downloads/TAVR/output_2/fig3_LASSO_coeff_paths.png)
    - Final model table: [table4_final_model_logistic_dev.xlsx](file:///Users/jiangzixi/Downloads/TAVR/output_2/table4_final_model_logistic_dev.xlsx)
    - ROC/Calibration: dev/val figures (links above)
    - Nomogram: [fig6_nomogram.png](file:///Users/jiangzixi/Downloads/TAVR/output_2/fig6_nomogram.png)
    - Performance summary: [table6_model_performance_summary.xlsx](file:///Users/jiangzixi/Downloads/TAVR/output_2/table6_model_performance_summary.xlsx)
    - Model compare (val): [fig7_ROC_models_compare_val.png](file:///Users/jiangzixi/Downloads/TAVR/output_2/fig7_ROC_models_compare_val.png), [table4b_model_auc_compare_val.xlsx](file:///Users/jiangzixi/Downloads/TAVR/output_2/table4b_model_auc_compare_val.xlsx)
- Part 3 (Subgroup performance, calibration, 1‑year outcomes, DCA):
  - Script: [run_step3.py](file:///Users/jiangzixi/Downloads/TAVR/step_3/run_step3.py)
  - Typical usage: `python step_3/run_step3.py <dataset_3.xlsx> <output_2> <output_3>`
  - Consumes final model metadata from Part 2 and produces subgroup ROC/calibration, 1‑year KM and DCA in [output_3](file:///Users/jiangzixi/Downloads/TAVR/output_3).

## Outputs Summary
- Part 1: [output_1](file:///Users/jiangzixi/Downloads/TAVR/output_1)
  - ROC and calibration for TVT‑like model, baseline tables, bootstrap metrics.
- Part 2: [output_2](file:///Users/jiangzixi/Downloads/TAVR/output_2)
  - Development vs validation performance (ROC, calibration).
  - Internal validation metrics JSON and final nomogram.
  - Final model metadata (variables, coefficients, scaler params).
- Part 3: [output_3](file:///Users/jiangzixi/Downloads/TAVR/output_3)
  - Subgroup AUC and calibration figures and tables.
  - 1‑year survival KM curves and subgroup c‑indices.
  - DCA at 1 year.

## Practical Notes
- Column names may originate in Chinese; the code normalizes, maps, and translates them to standardized labels internally.
- Development vs validation split only happens inside Part 2; Parts 1 and 3 operate on provided datasets without a train/test split unless explicitly coded for the task at hand.
- Captions in output folders provide human‑readable summaries for figures/tables.

