# Data Preprocessing

## Overview
Scope for understanding and preparing reliable model inputs from raw data.

## Technical scope
Initial dataset inspection, descriptive statistics, data quality checks, missing values, categorical and numerical transformations, scaling, and split-aware workflows.

## Relevant concepts and techniques
Dataset dimensions and schema, missingness, descriptive statistics, duplicate checks, correlation, imputation, encoding, scaling, outlier handling, preprocessing pipelines, and leakage prevention.

## Implementation approach
Fit transformations on training data only and document choices that may affect downstream interpretation.

## Planned practical work
The [Initial Data Understanding](01-initial-data-understanding/README.md) project demonstrates a first-pass inspection of the Titanic dataset with pandas. [Univariate EDA](02-univariate-eda/README.md) examines individual variable distributions, and [Bivariate and Multivariate EDA](03-bivariate-eda/README.md) explores relationships and time-based patterns across variables. Further preprocessing workflows will be documented as they are completed.

## Relevant tools and libraries
Python, pandas, NumPy, and scikit-learn.
