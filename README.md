
# GROUP67_CENG313

CENG313 project based on the Kaggle competition **NeurIPS – Open Polymer Prediction 2025**.

- Competition: https://www.kaggle.com/competitions/neurips-open-polymer-prediction-2025
- Course organization: https://github.com/ceng313-2026
- Notebook for Assignment 1: [`assignment1_eda_baseline.ipynb`](assignment1_eda_baseline.ipynb) ([open in Colab](https://colab.research.google.com/github/ceng313-2026/GROUP67_CENG313/blob/main/assignment1_eda_baseline.ipynb))

## Team

| Name | Student ID | GitHub username |
| :--- | :--- | :--- |
| Yusuf Emin Acar | 23118080089 | [yusuf8886147](https://github.com/yusuf8886147) |

**Group ID:** 67 (individual group)

## Project Description

The goal of the competition is to predict five physical properties of polymers directly from their chemical structure, given as a SMILES string.

| Target | Property | Unit |
| :--- | :--- | :--- |
| `Tg` | Glass transition temperature | °C |
| `FFV` | Fractional free volume | dimensionless |
| `Tc` | Thermal conductivity | W/(m·K) |
| `Density` | Polymer density | g/cm³ |
| `Rg` | Radius of gyration | Å |

Submissions are scored with a weighted MAE over the five targets (see the competition's Evaluation page). Since the competition is closed, we evaluate our models with a **held-out split (80% train / 20% test, `random_state=42`) of the labeled training data**, as allowed by the course instructions. Because the held-out split is not the official test set, our MAE/RMSE values are not directly comparable to the Kaggle leaderboard.

## Dataset

The data comes from the competition (`train.csv`, `test.csv`, `sample_submission.csv`). **Data files are not committed to this repository**; the notebook downloads them with the Kaggle API into `data/`.

`train.csv` contains 7,973 rows and 7 columns: `id`, `SMILES` and the five targets. Most target values are missing, because each polymer was measured for only a few properties:

| Column | Labeled rows | Missing (%) |
| :--- | ---: | ---: |
| `FFV` | 7,030 | 11.83 |
| `Tc` | 737 | 90.76 |
| `Rg` | 614 | 92.30 |
| `Density` | 613 | 92.31 |
| `Tg` | 511 | 93.59 |

Key observations from the EDA:

- Four of the five targets are labeled for fewer than 10% of the polymers, so each target has to be modeled on its own, much smaller subset.
- Only `FFV` has a large labeled set. `Tg`, `Density` and `Rg` have only a few hundred labeled samples each, so the test split for these targets is small and the metrics are noisy.
- The targets have very different scales (e.g. `Tg` in the tens to hundreds of °C vs. `FFV` around 0.3–0.4), so the errors can only be compared within the same target, and a weighted metric is needed for an overall score.
- Boxplots show outliers in several targets, which is why we avoid mean-based filling and why MAE is reported next to RMSE.

## Approach (Assignment 1: EDA and Baseline)

1. **EDA (`src/utils.py`)**: target distributions, correlation heatmap, missing value analysis and boxplots for outlier inspection.
2. **Preprocessing (`src/data.py`)**: target columns are **never imputed**. Filling them with the median would create synthetic labels and leak information into the evaluation. For each target, only the rows where that target is known are used for training and testing.
3. **Baseline models (`src/models.py`)**: three models are compared for each of the five targets:
   - Dummy Regressor (predicts the training mean),
   - Linear Regression,
   - Random Forest Regressor (`n_estimators=100`).

   The only feature used in this baseline is the **length of the SMILES string**. It is intentionally simple: it gives a reference point that the proposed solution in Assignment 2 has to beat.

## Results

Evaluation on the 20% held-out split, separately for each target (lower is better; best MAE per target in bold):

| Target | Model | MAE | RMSE |
| :--- | :--- | ---: | ---: |
| **Tg** | Dummy (Mean) | 81.1405 | 98.3658 |
| | Linear Regression | 78.1331 | 94.8620 |
| | Random Forest | **77.2824** | 95.8310 |
| **FFV** | Dummy (Mean) | 0.0215 | 0.0322 |
| | Linear Regression | 0.0209 | 0.0317 |
| | Random Forest | **0.0207** | 0.0316 |
| **Tc** | Dummy (Mean) | 0.0808 | 0.0925 |
| | Linear Regression | 0.0786 | 0.0922 |
| | Random Forest | **0.0681** | 0.0864 |
| **Density** | Dummy (Mean) | **0.1060** | 0.1325 |
| | Linear Regression | 0.1088 | 0.1353 |
| | Random Forest | 0.1084 | 0.1454 |
| **Rg** | Dummy (Mean) | 3.9269 | 4.7052 |
| | Linear Regression | 3.6387 | 4.5656 |
| | Random Forest | **3.6241** | 4.8020 |

### Discussion

- The SMILES length alone is a weak feature: compared with the mean predictor, the best model reduces MAE by only about 4.8% for `Tg`, 3.7% for `FFV` and 7.7% for `Rg`. The largest gain is for `Tc` (about 15.7%, Random Forest).
- For `Density`, neither Linear Regression nor Random Forest beats the mean predictor, which means that chain length carries almost no information about density.
- Random Forest has a lower MAE but a higher RMSE than the dummy model for `Density` and `Rg`. This suggests that it overfits the small labeled sets and makes some large errors.
- These results show the limitations of using only SMILES string length as a molecular representation. In Assignment 2, we investigated chemically meaningful molecular descriptors and fingerprints, target-specific regression models, supplementary datasets, and the competition's weighted MAE metric.

## Repository Structure

```text
GROUP67_CENG313/
├── README.md
├── assignment1_eda_baseline.ipynb
├── .gitignore
└── src/
    ├── data.py        # loading and preprocessing
    ├── models.py      # baseline models
    └── utils.py       # plots and helper functions
```

The `assignment2_solution.ipynb` notebook contains the completed proposed solution, molecular feature engineering workflow, model evaluation experiments, Kaggle submission results, and comparison with Assignment 1 baselines. Reusable code is maintained in the `src/` directory.

## How to Run (Assignment 1 and Assignment 2) 

1. Open `assignment1_eda_baseline.ipynb` in Google Colab.
2. **Kaggle API access:** save your Kaggle API token in Colab's *Secrets* tab (key icon in the left panel) under the name `KAGGLE_API_TOKEN` and enable notebook access. The notebook reads it with `userdata.get()`. Do not upload or commit `kaggle.json`.
3. Run all cells from top to bottom. The notebook will:
   - clone this repository so that the code in `src/` is used,
   - download the competition data into `data/`,
   - run the EDA and train and evaluate the baseline models.

Requirements: `pandas`, `numpy`, `scikit-learn`, `matplotlib`, `seaborn` (all preinstalled on Colab).


### Assignment 2

1. Open `assignment2_solution.ipynb` in Google Colab.
2. Add your Kaggle API token to Colab Secrets using the key name `CENG313KEY'` and enable notebook access. The trailing apostrophe is part of the Secret name.
3. Connect Google Drive when prompted. The notebook creates the project directories under `MyDrive/CENG313_Polymer_Project`.
4. The notebook downloads the competition datasets using the Kaggle API and stores intermediate data, models, and results in Google Drive.
5. Execute the notebook cells in order.

Do not upload Kaggle credentials or private tokens to GitHub.


## Assignment 2 – Proposed Solution

### 1. Project Objective

The objective of Assignment 2 was to develop and evaluate a machine learning solution for predicting five polymer properties from their molecular structures represented as SMILES strings.

Unlike the simple SMILES-length representation used in Assignment 1, the proposed solution uses chemically meaningful molecular descriptors and fingerprints generated with RDKit.

The five prediction targets are:

- Tg: Glass transition temperature
- FFV: Fractional free volume
- Tc: Thermal conductivity
- Density: Polymer density
- Rg: Radius of gyration

The official competition metric is weighted Mean Absolute Error (wMAE), where lower values indicate better performance.

### 2. Molecular Feature Engineering

RDKit was used to convert SMILES strings into molecular structures and numerical feature representations.

The base feature matrix combines:

- 35 molecular descriptors representing physicochemical and structural properties.
- 2,048-bit Morgan fingerprints generated with radius 2.

This produces 2,083 base features per molecule.

Additional fingerprints were generated to capture complementary molecular structure information:

- MACCS fingerprints: 167 features.
- AtomPair fingerprints: 2,048 features.
- TopologicalTorsion fingerprints: 2,048 features.

#### Target-Specific Feature Selection

Different additional fingerprints were selected for each prediction target.

| Target | Additional Fingerprint | Total Input Features |
|---|---|---:|
| Tg | TopologicalTorsion | 4,131 |
| FFV | MACCS | 2,250 |
| Tc | MACCS | 2,250 |
| Density | AtomPair | 4,131 |
| Rg | MACCS | 2,250 |

The selected fingerprint for each target was concatenated with the base Morgan feature matrix.

### 3. Supplementary Data and Leakage Prevention

Supplementary polymer datasets were evaluated to increase the number of available labeled samples.

The final supplementary data selection was:

| Target | Main Labeled Samples | Supplementary Samples | Total |
|---|---:|---:|---:|
| Tg | 511 | 46 | 557 |
| FFV | 7,030 | 859 | 7,889 |
| Tc | 737 | 120 | 857 |
| Density | 613 | 0 | 613 |
| Rg | 614 | 0 | 614 |

Supplementary data was used selectively according to target availability and data quality.

Canonical SMILES representations were used to identify equivalent molecular structures and reduce the risk of molecular structure leakage.

Three FFV supplementary samples overlapping with Kaggle test structures were removed before the final training workflow.

Missing target measurements were preserved. Each model was trained only on samples with an available measurement for its corresponding target.

### 4. Validation Strategy

A common development and holdout split was used for model development and evaluation:

| Split | Number of Samples |
|---|---:|
| Development Set | 6,378 |
| Holdout Set | 1,595 |
| Total | 7,973 |

The holdout structures were kept separate from model training.

Candidate model configurations were evaluated using five-fold cross-validation on development data. Final candidate models were assessed on the common holdout set using the competition's weighted MAE metric.

Target-level MAE and RMSE were also examined.

A paired bootstrap analysis was conducted to investigate the uncertainty of the performance difference between the baseline and enhanced strategies.

### 5. Model Development

Several regression algorithms were evaluated, including:

- Dummy Regressor
- Ridge Regression
- Random Forest
- Extra Trees
- Histogram-based Gradient Boosting

Separate models were selected for the five polymer properties rather than forcing a single algorithm and feature representation to predict all targets.

The final target-specific model families included Extra Trees and Histogram-based Gradient Boosting. Their configurations and feature dimensions are documented in the Assignment 2 notebook.

### 6. Experimental Results

#### 6.1 Assignment 1 Baseline Results on the Common Holdout

The three original Assignment 1 baseline models were re-evaluated using the same development and holdout IDs.

| Model | Holdout wMAE |
|---|---:|
| Dummy Regressor | 0.070422 |
| Linear Regression | 0.068057 |
| Random Forest | 0.067680 |

Random Forest achieved the best result among the Assignment 1 baseline models.

#### 6.2 Assignment 2 Model Comparison

The Morgan baseline and selected enhanced strategy were evaluated on the same holdout set.

| Strategy | Holdout wMAE |
|---|---:|
| Morgan Baseline | 0.02762672 |
| Selected Enhanced | 0.02773685 |

The Morgan baseline reduced the holdout error by approximately 59.18% compared with the best Assignment 1 baseline.

However, the selected enhanced strategy produced approximately 0.40% higher error than the Morgan baseline.

#### 6.3 Target-Level Performance Analysis

| Target | Morgan Baseline MAE | Enhanced Model MAE |
|---|---:|---:|
| Tg | 50.33365 | 51.28694 |
| FFV | 0.00654 | 0.00607 |
| Tc | 0.02992 | 0.02943 |
| Density | 0.04477 | 0.04543 |
| Rg | 1.43601 | 1.50525 |

The enhanced models improved FFV and Tc predictions, while slightly higher errors were observed for Tg, Density, and Rg.

This indicates that target-specific fingerprint selection can improve individual predictions, but does not necessarily improve the overall weighted metric.

#### 6.4 Paired Bootstrap Analysis

A paired bootstrap analysis was used to investigate the reliability of the performance difference.

- Observed wMAE difference: 0.00011013
- 95% confidence interval: [-0.00065920, 0.00089216]
- Probability that the enhanced strategy performs better: 38.99%

The confidence interval includes zero. Therefore, the experiments do not provide strong statistical evidence that the enhanced strategy is superior to the Morgan baseline.

#### 6.5 Kaggle Late Submission

The final five-target models were used to generate predictions in a Kaggle Notebook.

Since the competition was closed, the final submission was evaluated using Kaggle's Late Submission mechanism.

| Metric | Score |
|---|---:|
| Public Score | 0.07622 |
| Private Score | 0.09534 |

These are late-submission scores and do not represent an official leaderboard ranking.

### 7. Discussion and Conclusion

The results demonstrate that chemically meaningful molecular representations provide a substantial improvement over the simple SMILES-length baseline.

The Assignment 2 Morgan baseline achieved the best overall holdout performance among the evaluated approaches.

Although the target-specific enhanced models improved FFV and Tc predictions, their overall weighted MAE was slightly higher than the Morgan baseline. The paired bootstrap analysis also did not establish a statistically conclusive improvement.

These findings highlight the importance of consistent validation, data leakage prevention, target-specific analysis, and statistical evaluation.

The project produced five target-specific regression models, a reusable molecular feature extraction workflow, an independent holdout evaluation, and a Kaggle late submission.


## Progress Log

| Date | Work done |
| :--- | :--- |
| 10 Nov 2026 | Created the repository and selected the Kaggle competition. |
| 11 Nov 2026 | Implemented data loading and exploratory data analysis utilities. |
| 12 Nov 2026 | Implemented baseline models and corrected target-label handling to prevent data leakage. |
| 12 Nov 2026 | Evaluated Dummy Regressor, Linear Regression and Random Forest models for all five targets. |
| 12 Nov 2026 | Configured Kaggle API access using Google Colab Secrets. |
| 12 Nov 2026 | Updated project documentation and prepared the repository for the course organization and Assignment 1 milestone. |
| 25–26 Dec 2026 | Developed molecular feature engineering using RDKit descriptors and molecular fingerprints. |
| 26–27 Dec 2026 | Evaluated target-specific models using a common holdout set and conducted paired bootstrap analysis. |
| 27 Dec 2026 | Generated and evaluated the final five-target Kaggle Late Submission. |
| 27 Dec 2026 | Finalized the Assignment 2 notebook and documented experimental results and Kaggle scores. |

## Kaggle Submission History

The final Assignment 2 solution was evaluated through Kaggle's Late Submission mechanism because the competition was already closed.

| Date | Assignment | Submission | Evaluation Type | Public wMAE | Private wMAE | Status |
|---|---|---|---|---:|---:|---|
| 27 December 2026 | Assignment 2 | Final Five-Target Model | Late Submission | 0.07622 | 0.09534 | Scored – Not ranked |

### Submission Details

- Competition: [NeurIPS – Open Polymer Prediction 2025](https://www.kaggle.com/competitions/neurips-open-polymer-prediction-2025)
- Submission method: Kaggle Notebook / Late Submission
- Predicted targets: Tg, FFV, Tc, Density, Rg
- Evaluation metric: Weighted Mean Absolute Error (wMAE)
- Public Score: 0.07622
- Private Score: 0.09534

Lower wMAE values indicate better predictive performance. Since the competition was closed, this late submission received Public and Private scores but no official leaderboard ranking.

Assignment 1 baseline models were evaluated using the common held-out dataset instead of a separate Kaggle submission.

Submission history can be viewed on the [Kaggle Submissions page](https://www.kaggle.com/competitions/neurips-open-polymer-prediction-2025/submissions).
