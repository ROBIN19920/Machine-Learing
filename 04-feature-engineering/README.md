# Feature Engineering

## Overview
Feature engineering represents available data in forms that help machine-learning models learn useful patterns and support clear interpretation.

## Technical scope
This section begins with the concepts and workflow behind creating, transforming, extracting, and selecting model features. Later practical modules can apply these ideas to specific data types and modeling tasks.

## Relevant concepts and techniques
Domain knowledge, data representation, feature construction and transformation, feature extraction, feature selection, and data leakage prevention.

## Implementation approach
Keep transformations reproducible, validate them within the training workflow, and state their assumptions.

## Practical modules
The [Introduction to Feature Engineering](01-introduction-to-feature-engineering/README.md) provides the conceptual foundation.

- [Standardization and Feature Scaling](02-standardization-and-feature-scaling/README.md) demonstrates standardization with scikit-learn and a reproducible train-test workflow.
- [Normalization and Min-Max Scaling](03-normalization-and-min-max-scaling/README.md) implements Min-Max Scaling with scikit-learn on the Wine dataset and compares it conceptually with Mean Normalization, MaxAbs Scaling, and Robust Scaling.
- [Ordinal Encoding](04-ordinal-encoding/README.md) distinguishes nominal and ordinal categorical variables, applies `OrdinalEncoder` to explicitly ordered input features, and uses `LabelEncoder` for target labels with training-only fitting to avoid leakage.
- [One-Hot Encoding](05-one-hot-encoding/README.md) encodes nominal input features with pandas and scikit-learn, explains reference-category removal, and groups rare high-cardinality brands using training-only frequencies.
- [ColumnTransformer](06-column-transformer/README.md) compares manual preprocessing with a combined `ColumnTransformer` for fever imputation, cough ordinal encoding, gender/city one-hot encoding, and age passthrough.
- [Scikit-Learn Pipelines](07-sklearn-pipelines/README.md) compares manual and Pipeline-based preprocessing for Titanic classification, integrates `ColumnTransformer`, evaluates with cross-validation and hyperparameter tuning, and exports a fitted Pipeline for raw-input inference.
- [FunctionTransformer](08-function-transformer/README.md) covers mathematical feature transformations with `FunctionTransformer`, distribution analysis, model comparisons, and selective feature transformations with `ColumnTransformer`.

## Relevant tools and libraries
Python, pandas, NumPy, SciPy, and scikit-learn.
