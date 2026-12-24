# Online Learning Implementation

## Overview
This page accompanies [`online_learning.ipynb`](online_learning.ipynb), a reproducible demonstration of incremental regression training. Online learning updates a model as observations arrive, rather than fitting a fresh model from the entire accumulated dataset at every update.

## Why `SGDRegressor`?
`sklearn.linear_model.SGDRegressor` fits a linear regression model using stochastic gradient descent. It supports `partial_fit()`, which performs an incremental update using the supplied batch while retaining the current model parameters. The notebook calls `fit()` only for the initial model fit and `partial_fit()` for later batches.

The example uses a `StandardScaler` fitted on the initial training batch and then updated with each incoming training batch using `partial_fit()`. The held-out test set is never used to fit the scaler or model. This keeps feature dimensions consistent and avoids fitting preprocessing on future test observations. In a live application, changing scaler statistics can change the representation of inputs; scaler and estimator updates should be managed and evaluated together.

## What the notebook demonstrates
- Generate reproducible synthetic regression observations with a real relationship between features and a continuous target.
- Fit an initial model and report mean absolute error (MAE) and root mean squared error (RMSE) on a separate test set.
- Simulate sequential data batches and update model and scaler incrementally.
- Track observation counts and evaluation metrics across update stages.
- Plot actual versus predicted values and metric changes.

The synthetic data keeps the underlying relationship stable. It demonstrates the mechanics of incremental updates, not adaptation to concept drift or production performance.

## Run the notebook
From the repository root, install the required packages and launch Jupyter:

```bash
python -m pip install numpy pandas matplotlib scikit-learn jupyter
python -m jupyter notebook 02-machine-learning-fundamentals/05-online-learning-implementation/online_learning.ipynb
```

Run the cells from top to bottom. The notebook does not require external data files.

## Expected observations
The initial fit should produce useful predictions because the synthetic target is generated from the input features with added noise. Incremental updates should continue to train on additional observations without reinitializing the model. MAE and RMSE can vary across stages because each evaluation is measured on a finite test sample and the optimizer continues adjusting parameters; a steadily decreasing metric is not guaranteed.
