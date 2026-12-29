# ColumnTransformer for Mixed-Type Preprocessing

## Overview

This module compares manual mixed-type preprocessing with scikit-learn's `ColumnTransformer` on a small COVID toy dataset. It imputes missing fever values, ordinal-encodes cough, one-hot encodes gender and city, and retains age without transformation. It focuses on preprocessing and does not train a predictive model.

## Learning objectives

- Inspect mixed numerical and categorical data before transforming it.
- Fit each data-dependent transformer using training rows only.
- Apply separate preprocessing to selected columns and preserve row order.
- Compare manual array assembly with a single `ColumnTransformer` object.
- Inspect transformed dimensions and feature names.

## Problem of mixed-type preprocessing

Columns can have different meanings and data types. Numerical age can pass through unchanged; fever contains missing numerical values that need imputation; cough has ordered levels; gender and city are nominal categories. Applying one transformation to every column would either be inappropriate for some fields or lose useful information. `ColumnTransformer` applies a specified transformer to each selected column group and handles the combined output.

## Dataset description

The local [`covid_toy.csv`](data/covid_toy.csv) dataset contains 100 rows and six columns: `age`, `gender`, `fever`, `cough`, `city`, and `has_covid`. The verified source contains 10 missing fever values. Age and fever are numerical, gender and city are nominal, cough is ordinal (`Mild < Strong`), and `has_covid` is the target. The target is kept out of the preprocessing input.

## Transformations applied to each column

- `fever`: default mean imputation, learned from training rows.
- `cough`: ordinal encoding with `Mild = 0` and `Strong = 1`.
- `gender`, `city`: one-hot encoding with the first category dropped and unknown categories ignored.
- `age`: passthrough without transformation.

## Manual preprocessing approach

The notebook fits separate transformer objects on their training subsets, transforms each matching test subset with the same fitted object, extracts age in its existing row order, and concatenates the arrays in the same order as the later `ColumnTransformer` output. This makes the resulting values directly comparable.

## Limitations of manual preprocessing

Manual handling requires repeated column selection, multiple transformer objects, separate train/test transformations, and careful output concatenation. As the number of columns and transformations grows, this becomes harder to maintain and easier to misalign.

## ColumnTransformer approach

One `ColumnTransformer` declares the transformer name, object, and columns together. Its `remainder="passthrough"` setting retains age, the only column not explicitly assigned a transformer. Fitting the object on training data learns the required imputation and category parameters; calling `transform` on test data reuses them and preserves a consistent output layout.

## Project structure

```text
06-column-transformer/
├── README.md
├── column_transformer.ipynb
└── data/
    └── covid_toy.csv
```

## Technologies and libraries

- Python
- pandas and NumPy
- scikit-learn (`SimpleImputer`, `OrdinalEncoder`, `OneHotEncoder`, `ColumnTransformer`, and `train_test_split`)
- Jupyter Notebook

## How to run the notebook

Install the repository dependencies from the repository root, then launch Jupyter from this module directory so its relative data path resolves:

```bash
python -m pip install -r requirements.txt
cd 04-feature-engineering/06-column-transformer
jupyter notebook column_transformer.ipynb
```

## Train-test leakage prevention

The notebook splits the data before fitting any imputer or encoder. The manual transformers and the `ColumnTransformer` learn their statistics and categories from `X_train` only. Their fitted `transform` methods are then reused for `X_test`; the test data is never used to fit preprocessing parameters.

## Comparison of both approaches

Both approaches use the same transformers and output-column order. The notebook compares train and test shapes, displays transformed rows and feature names, and checks numerical equivalence. Manual preprocessing exposes each step but requires explicit assembly. `ColumnTransformer` keeps the column-to-transformer mapping together and makes the combined transformation easier to maintain.

## Key takeaways

Different data columns can require different transformations. Manual preprocessing makes those operations visible but involves repeated selection and concatenation. `ColumnTransformer` organizes the same operations in one object, and `remainder="passthrough"` keeps unassigned columns such as age. In both approaches, fit preprocessing only on training data and reuse it for held-out data.
