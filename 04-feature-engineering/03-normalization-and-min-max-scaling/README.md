# Normalization and Min-Max Scaling

## Overview

This module demonstrates feature-wise Min-Max Scaling on selected columns from the Wine dataset. It includes a practical train-test workflow and a concise conceptual comparison of other normalization techniques.

## Learning objectives

- Explain why feature scale matters for some machine learning algorithms.
- Apply `MinMaxScaler` after splitting data, fitting it only on training features.
- Preserve feature names and row indices in scaled DataFrames.
- Verify learned training bounds and interpret test values outside those bounds.
- Compare Min-Max Scaling conceptually with Mean Normalization, MaxAbs Scaling, Robust Scaling, and standardization.

## Normalization fundamentals

Normalization is a family of feature-scaling approaches that changes the scale of numerical values. Min-Max Scaling maps values using the feature minimum and maximum, while Mean Normalization centers values around their mean and scales by the feature range. MaxAbs Scaling divides by the maximum absolute value, and Robust Scaling centers by the median and scales by the interquartile range.

## Min-Max Scaling formula

\[
X_{scaled} = \frac{X - X_{min}}{X_{max} - X_{min}}
\]

`X` is the original feature value, `X_min` and `X_max` are its minimum and maximum learned from training data, and `X_scaled` is the transformed value. With the default `feature_range=(0, 1)`, nonconstant training features map to the unit interval. Constant features are handled by scikit-learn without division by zero.

## Other techniques covered conceptually

- **Mean Normalization:** subtract the feature mean and divide by the feature range. Values are centered near zero, though the exact endpoints depend on where the mean lies between the minimum and maximum.
- **MaxAbs Scaling:** divide by the largest absolute value. It scales positive and negative values into `[-1, 1]` and does not shift zero, which suits sparse data.
- **Robust Scaling:** subtract the median and divide by the interquartile range (`Q3 - Q1`). It is less sensitive to extreme values than Min-Max Scaling, though it does not remove outliers.

These techniques are described in the notebook; the practical scaler implementation is Min-Max Scaling only.

## Dataset description and provenance

The local file is the headerless Wine dataset at [`data/wine_data.csv`](data/wine_data.csv). The source file contains 178 rows and 14 numeric columns. The notebook verifies that structure, then selects the first three columns as `Class label`, `Alcohol`, and `Malic acid`. The class label is used to color plots; Alcohol and Malic acid are the features being scaled.

The CSV was obtained from the [public dataset file](https://raw.githubusercontent.com/campusx-official/100-days-of-machine-learning/main/day25-normalization/wine_data.csv). The notebook loads the local copy and requires no network access at runtime.

## Technologies and libraries

- Python
- pandas and NumPy
- Matplotlib and Seaborn
- scikit-learn (`train_test_split` and `MinMaxScaler`)
- Jupyter Notebook

## Project structure

```text
03-normalization-and-min-max-scaling/
├── README.md
├── normalization.ipynb
└── data/
    └── wine_data.csv
```

## Implementation workflow

1. Load the headerless local CSV and verify its dimensions and first three positional columns.
2. Name the selected columns and inspect their types, missing values, descriptive statistics, and class distribution.
3. Visualize the original Alcohol and Malic acid values by class.
4. Split the two features and class target with a 70/30 split and `random_state=0`.
5. Fit `MinMaxScaler` on `X_train` only, then transform both training and test features with the same fitted scaler.
6. Restore DataFrame columns and indices, verify training minima and maxima, and compare before/after plots.

## How to run the notebook

Install the repository dependencies from the repository root, then run Jupyter from this module directory so the notebook's relative data path resolves:

```bash
python -m pip install -r requirements.txt
cd 04-feature-engineering/03-normalization-and-min-max-scaling
jupyter notebook normalization.ipynb
```

## Technical considerations

- Split before fitting the scaler. Fitting on the full dataset would let held-out observations influence the learned minima and maxima.
- The scaler is fitted on `X_train`; the same fitted object transforms `X_test`. Test values can fall outside `[0, 1]` if they lie beyond the training bounds. The notebook does not clip them.
- Min-Max Scaling is sensitive to outliers. An extreme training value can stretch the feature range and leave the main body of values in a narrow interval; scaling does not remove outliers.
- Min-Max Scaling is affine for each feature. It preserves that feature's ordering and marginal distribution shape, while independently rescaling axes changes the joint geometry of a scatter plot.
- Scaling needs depend on the algorithm, data distribution, and task. Compare preprocessing choices experimentally rather than assuming one is always best.

## Standardization versus normalization

The [Standardization and Feature Scaling](../02-standardization-and-feature-scaling/README.md) module uses `StandardScaler`, which subtracts a training mean and divides by a training standard deviation. Min-Max Scaling uses training minima and maxima to map the training range into a selected interval. Standardization generally produces unbounded values; Min-Max Scaling bounds the training values under its configured range. Both scalers must be fitted on training data only, and both can be affected by outliers in different ways.

## Key takeaways

Min-Max Scaling uses `(X - X_min) / (X_max - X_min)` to map nonconstant training features into `[0, 1]` with the default configuration. Fit after splitting, transform test data with the same scaler, and check whether outliers or algorithm behavior make this choice suitable. Mean Normalization, MaxAbs Scaling, Robust Scaling, and standardization use different centers and scales, so the right method depends on the data and task.
