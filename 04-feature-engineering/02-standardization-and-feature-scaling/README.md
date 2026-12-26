# Standardization and Feature Scaling

## Overview

This module demonstrates how standardization changes numerical features and how to apply it without leaking information from held-out data. The practical example uses `Age` and `EstimatedSalary` from a binary classification dataset and compares Logistic Regression on the same train-test split before and after scaling.

## Learning objectives

- Explain why differing feature scales can affect distance and optimization calculations.
- Apply `StandardScaler` with training-only fitting and consistent transformation of held-out data.
- Preserve feature names and row indices when converting scaled arrays back to pandas DataFrames.
- Inspect standardized statistics, visualize the transformation, and compare model accuracy.
- Explain the scaler's sensitivity to extreme values.

## Standardization concepts

Standardization subtracts a feature's training mean and divides by its training standard deviation. It centers the training feature and gives it unit population variance when the feature is nonconstant. The transformation preserves observation ordering and the shape of an individual feature's distribution, but it does not remove outliers.

## Mathematical formula

\[
z = \frac{x - \text{mean}}{\text{standard deviation}}
\]

`x` is an observed value; `mean` and `standard deviation` are learned from that feature in the training set; `z` is the standardized value. This module covers standardization with `StandardScaler`; it does not implement normalization or other scaling methods.

## Dataset description and provenance

The notebook uses the Social Network Ads classification CSV. The source file contains `User ID`, `Gender`, `Age`, `EstimatedSalary`, and `Purchased`. The experiment retains `Age` and `EstimatedSalary` as features and `Purchased` as the target; `User ID` is an identifier, and `Gender` is outside this two-feature experiment. The notebook inspects the source columns, shape, data types, missing values, descriptive statistics, and target distribution before selecting model columns.

The CSV is stored locally at [`data/Social_Network_Ads.csv`](data/Social_Network_Ads.csv) and was obtained from the [public dataset file](https://raw.githubusercontent.com/campusx-official/100-days-of-machine-learning/main/day24-standardization/Social_Network_Ads.csv). The notebook reads this local copy and does not download data at runtime.

## Technologies and libraries

- Python
- pandas and NumPy
- Matplotlib and Seaborn
- scikit-learn (`train_test_split`, `StandardScaler`, `LogisticRegression`, and `accuracy_score`)
- Jupyter Notebook

## Project structure

```text
02-standardization-and-feature-scaling/
├── README.md
├── standardization.ipynb
└── data/
    └── Social_Network_Ads.csv
```

## Implementation workflow

1. Load and inspect the local CSV, then retain the two specified features and target.
2. Split the data using a 70/30 train-test split with `random_state=0`.
3. Fit `StandardScaler` on `X_train` only; transform both `X_train` and `X_test` with the same fitted scaler.
4. Restore DataFrame columns and indices, then verify training means and population standard deviations.
5. Compare feature plots and Logistic Regression accuracy using the same split.
6. Use a separate copy of training features to demonstrate how one extreme observation affects learned scaling parameters.

The split must happen before fitting the scaler because its means and standard deviations are calculated from data. If test rows were included during fitting, information from the held-out set would influence preprocessing and could make the evaluation misleading.

## How to run the notebook

Install the dependencies from the repository root, then start Jupyter from this module directory so its relative data path resolves:

```bash
python -m pip install -r requirements.txt
cd 04-feature-engineering/02-standardization-and-feature-scaling
jupyter notebook standardization.ipynb
```

## Key technical considerations

- Fit a data-dependent scaler only on training features, and reuse it for held-out data.
- `StandardScaler` returns NumPy arrays; the notebook restores the original feature names and row indices.
- `StandardScaler` uses population variance for scaling; pandas `.describe()` reports sample standard deviation, so the displayed sample standard deviation may be close to rather than exactly one.
- Logistic Regression may benefit from comparable feature scales, but scaling does not guarantee a higher accuracy score.
- Extreme values affect the mean and standard deviation. Standardization does not remove those values.
- Whether scaling is needed depends on the algorithm and implementation. Distance-, projection-, and many optimization-based methods generally benefit; tree-based models generally do not require it.

## Key takeaways

Standardization applies \(z = (x - \text{mean}) / \text{standard deviation}\), centering training features and scaling their variance. Split first, fit on training data only, and transform test data with the same parameters to prevent leakage. Scaling can affect model behavior, remains sensitive to outliers, and is most relevant for algorithms that depend on distances, projections, or optimization.
