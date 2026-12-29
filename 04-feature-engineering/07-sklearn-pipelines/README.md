# Scikit-Learn Pipelines

## Overview

This module compares manual preprocessing and model training with an integrated scikit-learn `Pipeline` on the Titanic classification dataset. It uses `ColumnTransformer` to apply the right transformation to each input column, compares test accuracy, evaluates the full workflow with cross-validation and `GridSearchCV`, saves the selected fitted Pipeline, and predicts from a raw passenger record.

## Learning objectives

- Impute numerical and categorical missing values with suitable strategies.
- One-hot encode nominal inputs while keeping train and test feature layouts consistent.
- Assemble and evaluate a manually preprocessed model.
- Use `ColumnTransformer` and `Pipeline` to combine preprocessing with a classifier.
- Use cross-validation and hyperparameter search without fitting transformations on held-out data.
- Save and reload the complete fitted preprocessing-and-model workflow for raw-input inference.

## Why pipelines are needed

A model often needs multiple preprocessing steps before it can use data. A Pipeline connects those steps so transformed output flows to the next step in order. This gives training, validation, and inference one consistent workflow. Intermediate Pipeline steps transform features; the final step is the estimator that learns to predict the target. `Pipeline` uses explicit step names, while `make_pipeline` generates names from component classes.

## Dataset description and provenance

The local [`train.csv`](data/train.csv) file contains the Titanic training data, including the `Survived` target and passenger features. The notebook verifies its schema, types, missing-value counts, descriptive statistics, and target distribution. The local copy came from the [source CSV](https://raw.githubusercontent.com/campusx-official/100-days-of-machine-learning/main/day29-sklearn-pipelines/train.csv); network access is not needed when running the notebook.

The experiment removes `PassengerId`, `Name`, `Ticket`, and `Cabin`. These fields are excluded for this focused baseline because they are identifiers, free-text or high-cardinality ticket information, and a very sparse field. The remaining model inputs are `Pclass`, `Sex`, `Age`, `SibSp`, `Parch`, `Fare`, and `Embarked`; the target is `Survived`.

## Manual preprocessing workflow

After a seeded 80/20 train-test split, the notebook fits a mean `SimpleImputer` on training `Age` and a most-frequent imputer on training `Embarked`. It fits one `OneHotEncoder` for `Sex` and another on imputed `Embarked` values, both with `handle_unknown="ignore"`. The remaining numeric columns pass through. Transformed blocks are concatenated in a documented order before fitting a `DecisionTreeClassifier`.

## Limitations of manual preprocessing

Manual handling requires multiple fitted objects, repeated column selection, explicit concatenation, and consistent feature ordering. Inference must repeat those exact operations. Separately serializing or loading each transformer and the classifier creates more opportunities for mismatch between training and prediction.

## Pipeline-based workflow

The notebook builds a `ColumnTransformer` and chains it with a `DecisionTreeClassifier` in an explicitly named `Pipeline`. Both workflows use the same split and seeded classifier. The comparison reports actual test accuracy from the executed notebook; it does not hardcode performance values.

## ColumnTransformer integration

The `ColumnTransformer` imputes `Age` with the training mean, one-hot encodes `Sex`, and applies a nested imputation-then-encoding Pipeline to `Embarked`. `remainder="passthrough"` retains `Pclass`, `SibSp`, `Parch`, and `Fare`. The nested `Embarked` branch ensures missing values are filled before the encoder learns categories.

## Cross-validation and GridSearchCV

Five-fold `cross_val_score` receives the complete Pipeline so preprocessing is refitted inside each fold. `GridSearchCV` also receives the whole Pipeline, searches `classifier__max_depth` over a small set of values, uses accuracy scoring, and fits on training data only. The held-out test set remains reserved for the final manual-versus-Pipeline evaluation.

## Model serialization

The notebook saves the best fitted estimator from GridSearchCV to `models/titanic_pipeline.joblib`. The serialized Pipeline contains both fitted preprocessing transformations and the classifier. The `.joblib` artifact is generated locally when the notebook runs and is ignored by Git; `models/.gitkeep` keeps the output directory present in the repository.

## Inference with raw input

The notebook and [`predict_with_pipeline.py`](predict_with_pipeline.py) create a DataFrame with the seven original feature columns and pass it directly to the loaded Pipeline. Inference does not manually impute or encode values. Training fits the transformations and estimator; inference reuses the fitted transformations before obtaining a prediction. The example output is an illustrative model prediction, not a verified historical fact.

## Project structure

```text
07-sklearn-pipelines/
├── README.md
├── sklearn_pipelines.ipynb
├── predict_with_pipeline.py
├── data/
│   └── train.csv
└── models/
    └── .gitkeep
```

After running the notebook, the generated local artifact appears at `models/titanic_pipeline.joblib`.

## Technologies and libraries

- Python
- pandas and NumPy
- scikit-learn (`SimpleImputer`, `OneHotEncoder`, `ColumnTransformer`, `Pipeline`, `DecisionTreeClassifier`, `cross_val_score`, and `GridSearchCV`)
- joblib, supplied as a scikit-learn dependency
- Jupyter Notebook

## How to run the notebook

Install the root dependencies, change into this module directory, and run the notebook from there so its relative data and model paths resolve:

```bash
python -m pip install -r ../../requirements.txt
cd 04-feature-engineering/07-sklearn-pipelines
jupyter notebook sklearn_pipelines.ipynb
```

Execute all cells from top to bottom. This creates the local Pipeline artifact needed by the inference script.

## How to run the inference script

From this module directory, after executing the notebook:

```bash
python predict_with_pipeline.py
```

The script locates the model relative to its own file, checks for a missing artifact, loads the Pipeline, and predicts directly from the documented raw passenger fields.

## Technical considerations

- Split before fitting preprocessing, and fit manual transformations only on `X_train`.
- Reuse each fitted manual transformer for both the training and test rows.
- Use the same feature order and classifier configuration for the manual and Pipeline comparison.
- The nested `Embarked` Pipeline applies imputation before encoding within the `ColumnTransformer`.
- `sparse_output=False` is compatible with the repository's `scikit-learn>=1.3` dependency and keeps this small example easy to inspect.
- The test split is used for evaluation only; cross-validation and grid search use training data.
- The model file is generated locally and should be recreated by executing the notebook.

## Key takeaways

Manual preprocessing is useful for seeing each step, but it makes consistent ordering and inference code the user's responsibility. `ColumnTransformer` handles column-specific transformations, and `Pipeline` connects them to the estimator. Cross-validation and parameter search can evaluate the complete workflow without leaking preprocessing information across folds. Saving the fitted Pipeline keeps the same transformations available when new raw records are predicted.
