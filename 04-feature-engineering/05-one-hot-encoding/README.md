# One-Hot Encoding

## Overview

This module demonstrates one-hot encoding for nominal categorical input features. It compares pandas and scikit-learn approaches, explains reference-category removal, and groups infrequent car brands using frequencies from training data only.

## Learning objectives

- Explain nominal and ordinal categorical data and why nominal values should not receive arbitrary ranked codes.
- Create binary indicator columns with `pd.get_dummies()` and scikit-learn's `OneHotEncoder`.
- Explain the dummy variable trap and when dropping a reference category can be useful.
- Preserve train-test feature consistency and handle unseen feature categories.
- Reduce brand cardinality by grouping rare training categories and applying the same mapping to test data.

## Nominal and ordinal categorical data

Nominal categories have no inherent order, such as color, fuel type, or car brand. Assigning them arbitrary integers can imply a false ranking. Ordinal categories have a meaningful order and may be represented with ordered codes when that order is justified. See the [Ordinal Encoding module](../04-ordinal-encoding/README.md) for that distinct case.

## One-Hot Encoding fundamentals

One-Hot Encoding creates one binary indicator column per category. A row has `1` in the column for its category and `0` in the other category columns. These indicators represent membership without imposing a numeric ranking. High-cardinality features can create many columns, increasing dimensionality and the number of rare indicators.

## Dummy variable trap

For an exhaustive, mutually exclusive feature with three categories, the three indicator columns sum to one for every row. With an intercept, one column can be exactly derived from the other two, creating perfect multicollinearity in a linear model. Dropping one reference category leaves two indicators; if both are zero, the omitted category is inferred. Dropping a category is a modeling choice, especially for linear models with an intercept, and is not required for every model.

## Reference-category removal

`drop_first=True` in pandas or `drop="first"` in scikit-learn omits a reference category for each encoded feature. The reference is determined by the encoder's category ordering. The notebook compares output column counts with and without dropping the first category.

## Pandas implementation

`pd.get_dummies()` is concise for exploratory transformations and can target selected columns. Its category columns are generated from the data passed to that call, so independently transforming train and test data can result in misaligned columns. The notebook uses it for focused demonstrations and uses a fitted scikit-learn encoder for the train-test example.

## Scikit-learn implementation

`OneHotEncoder` learns categories from training data and reuses them when transforming test data. The notebook uses `drop="first"`, `sparse_output=False`, `handle_unknown="ignore"`, and an integer output dtype for a small, readable Fuel and Owner encoding. It also shows how an unknown feature category is handled and explains that ignored values become all-zero indicators for that feature.

## Dataset description and provenance

The local [`cars.csv`](data/cars.csv) file contains 8,128 rows and five columns: `brand`, `km_driven`, `fuel`, `owner`, and `selling_price`. The notebook inspects its schema, missingness, and category frequencies. Fuel and Owner are nominal features; `km_driven` is numeric; `selling_price` is the target. Brand is handled separately because it has higher cardinality.

The dataset was obtained from the [source CSV](https://raw.githubusercontent.com/campusx-official/100-days-of-machine-learning/main/day27-one-hot-encoding/cars.csv). The notebook reads the local copy and does not need network access at runtime.

## High-cardinality categorical features

Brand has many distinct categories, including infrequent brands. After splitting, the notebook counts Brand values in `X_train`, groups brands with fewer than 100 training observations into `Other`, and applies that same training-derived mapping to test rows. Missing values remain missing. This reduces the number of brand indicators without using test frequencies to determine which categories are rare.

## Project structure

```text
05-one-hot-encoding/
├── README.md
├── one_hot_encoding.ipynb
└── data/
    └── cars.csv
```

## Technologies and libraries

- Python
- pandas and NumPy
- Matplotlib
- scikit-learn (`train_test_split` and `OneHotEncoder`)
- Jupyter Notebook

## Implementation workflow

1. Inspect the local dataset's schema, types, missingness, and category frequencies.
2. Demonstrate pandas dummy columns and the effect of dropping a reference category on a small example.
3. Split the car data into train and test sets before fitting encoders.
4. Fit `OneHotEncoder` on training Fuel and Owner values and reuse it for test values.
5. Derive rare Brand categories from training frequencies only, apply the mapping to both splits, and encode the grouped Brand values.
6. Assemble numeric and encoded categorical inputs with aligned row indices.

## How to run the notebook

Install the repository dependencies from the repository root, then launch Jupyter from this module directory so the notebook's relative dataset path resolves:

```bash
python -m pip install -r requirements.txt
cd 04-feature-engineering/05-one-hot-encoding
jupyter notebook one_hot_encoding.ipynb
```

## Key technical considerations

- Split before fitting an encoder. Training-only category discovery prevents held-out data from influencing the fitted feature representation.
- Use the same fitted encoder to transform train and test data so both have the same columns.
- With `handle_unknown="ignore"`, an unseen category transforms to zeros across that feature's indicator columns. When `drop="first"` is also used, that representation is indistinguishable from the dropped reference category; interpret the combination with care.
- A rare-category threshold must be computed from training rows and then reused for test rows. This notebook uses fewer than 100 observations, keeps missing values unchanged, and maps unseen test brands to `Other`.
- `sparse_output=False` is appropriate for these small selected encodings. Sparse output can reduce memory use when a high-cardinality encoding creates a large, mostly-zero matrix.
- Dropping a category is useful in some linear models with an intercept, but is not universally necessary.

## Key takeaways

One-Hot Encoding represents nominal categories with binary indicators and avoids assigning them an artificial order. Pandas offers a quick transformation, while a fitted scikit-learn encoder maintains a consistent train-test schema and can ignore unknown categories. Reference-category removal can address redundant indicators for some linear models. Training-only rare-category grouping reduces high-cardinality Brand output while preserving a reusable mapping.
