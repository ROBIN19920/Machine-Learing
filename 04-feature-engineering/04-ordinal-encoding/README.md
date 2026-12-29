# Ordinal Encoding

## Overview

This module demonstrates encoding categorical data for a small customer purchase dataset. `OrdinalEncoder` transforms two input features with domain-defined order; `LabelEncoder` encodes target classes. The nominal `Gender` column is inspected but excluded from this experiment.

## Learning objectives

- Distinguish numerical and categorical data, and nominal and ordinal categories.
- Specify meaningful category order explicitly with `OrdinalEncoder`.
- Use `LabelEncoder` for target labels in this workflow.
- Fit encoders on training data and reuse them for held-out rows.
- Preserve feature names and row indices in the encoded output.

## Numerical and categorical data

Numerical values represent measurable or countable quantities, such as age. Categorical values identify groups or labels, such as gender, review, education, or purchase status. Many algorithms expect numeric inputs, so categorical variables may need an appropriate encoding.

## Nominal versus ordinal categorical data

Nominal categories have no inherent order. Examples include city, country, and gender. Assigning arbitrary integers to nominal input categories can falsely suggest that one category is greater than another; one-hot encoding is a common approach and is not implemented in this module.

Ordinal categories have a meaningful order. Here, review levels follow `Poor < Average < Good`, and education levels follow `School < UG < PG`. The ordering must come from the domain meaning, not an arbitrary code assignment.

## OrdinalEncoder

`OrdinalEncoder` is intended for categorical input features. This notebook supplies the order for each feature explicitly, fits on `X_train`, and applies the fitted encoder to both training and test rows. The resulting integer codes preserve the specified order.

## LabelEncoder

`LabelEncoder` is used here for the target variable, `Purchased`. It learns target classes from `y_train` and maps them to integer class IDs. Those IDs identify classes; they do not imply an ordinal ranking between `No` and `Yes`. In this workflow, `LabelEncoder` is not used for nominal input features.

## Dataset description and provenance

The local [`customer.csv`](data/customer.csv) source has 50 rows and five columns: `age`, `gender`, `review`, `education`, and `purchased`. It contains no missing values. The notebook verifies the source schema and observed categories before preparing the experiment. Age is numerical; Gender is nominal; Review and Education are ordinal; Purchased is the target.

The dataset was obtained from the [source CSV](https://raw.githubusercontent.com/campusx-official/100-days-of-machine-learning/main/day26-ordinal-encoding/customer.csv). The notebook loads the local file and does not need network access at runtime.

## Project structure

```text
04-ordinal-encoding/
├── README.md
├── ordinal_encoding.ipynb
└── data/
    └── customer.csv
```

## Technologies and libraries

- Python
- pandas and NumPy
- scikit-learn (`train_test_split`, `OrdinalEncoder`, and `LabelEncoder`)
- Jupyter Notebook

## Implementation workflow

1. Load the local CSV and inspect its shape, columns, types, missing values, and observed categories.
2. Select `Review` and `Education` as input features and `Purchased` as the target; exclude `Gender` from ordinal encoding.
3. Split the rows into training and test sets.
4. Fit `OrdinalEncoder` with the explicit feature category order on training features only, then transform both sets.
5. Fit `LabelEncoder` on training target labels only and transform training and test labels with the same encoder.
6. Display category mappings and a final aligned encoded training dataset.

## How to run the notebook

Install the repository dependencies from the repository root, then launch Jupyter from this module directory so the notebook's relative data path resolves:

```bash
python -m pip install -r requirements.txt
cd 04-feature-engineering/04-ordinal-encoding
jupyter notebook ordinal_encoding.ipynb
```

## Important technical considerations

- Fit encoders on training data and reuse them for test or production data to avoid leakage.
- The explicit ordinal order must reflect real domain meaning. Do not impose an order on nominal categories without justification.
- `OrdinalEncoder` raises an error for unknown categories by default. `handle_unknown="use_encoded_value"` with a distinct `unknown_value` can be configured when unseen feature categories are expected; that behavior is not needed for the primary example.
- `LabelEncoder` is used for target labels in this workflow. A test target containing a class never seen in training cannot be transformed by the fitted label encoder.
- One-hot encoding is a separate technique for nominal input features and is not implemented here.

## Key takeaways

Encoding represents categorical values numerically when required by a model. `OrdinalEncoder` is appropriate when input categories have a meaningful order and that order is specified explicitly. `LabelEncoder` maps target classes to IDs without assigning them an ordinal meaning. Split first, fit on training data only, and keep nominal `Gender` outside this ordinal encoding experiment.
