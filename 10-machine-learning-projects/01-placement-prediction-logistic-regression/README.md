# Placement Prediction with Logistic Regression

## Project overview
This project demonstrates a compact classification workflow using logistic regression to predict a binary placement outcome from CGPA and IQ. It covers loading a local CSV, inspecting and preparing the data, scaling features, splitting the data, fitting a classifier, evaluating accuracy, visualizing its decision regions, and exporting the fitted classifier with pickle.

This is a small educational dataset. Its accuracy is not evidence that the model can predict real-world placement outcomes or generalize to students outside this dataset.

## Problem and dataset
The task is binary classification: predict whether a record is labeled as placed (`1`) or not placed (`0`). The dataset contains 100 rows and the following columns after removing its index column:

| Column | Role | Description |
| --- | --- | --- |
| `cgpa` | Input feature | Student CGPA value |
| `iq` | Input feature | Student IQ value |
| `placement` | Target | Binary outcome, `0` or `1` |



## Libraries
- NumPy and pandas for numerical and tabular data handling.
- Matplotlib for exploratory and decision-region plots.
- scikit-learn for the train-test split, feature scaling, logistic regression, and accuracy calculation.
- mlxtend for `plot_decision_regions`.
- pickle from the Python standard library for classifier export.

## Workflow
The notebook follows these steps:

1. Load `placement.csv`, inspect its rows, schema, and dimensions, then remove the unnecessary first index column.
2. Plot CGPA against IQ with placement encoded by color.
3. Set `X` to the two input features and `y` to the placement target.
4. Split the data into 90% training and 10% test subsets. The split is unseeded, so results can vary between executions.
5. Fit `StandardScaler` on `X_train` and use that fitted scaler to transform `X_test`. Scaling puts features with different numerical ranges on comparable scales for model fitting.
6. Train `LogisticRegression` on the scaled training data, predict the test labels, and calculate accuracy.
7. Plot the classifier's decision regions over the scaled training examples.
8. Export the fitted classifier to `model.pkl` in the project directory.

## Setup and run
From this project directory, install the required packages and launch the notebook:

```bash
python -m pip install numpy pandas matplotlib scikit-learn mlxtend jupyter
python -m jupyter notebook placement_prediction.ipynb
```

Run the cells from top to bottom. The relative path `placement.csv` expects the notebook kernel to use this project directory as its working directory. The final cell writes `model.pkl` here.

## Evaluation and visualization
`accuracy_score(y_test, y_pred)` reports the fraction of held-out test labels that match the predictions. With only 10 test rows, each row has a large effect on the score, and the unseeded split can produce different results. Accuracy from this educational sample should not be treated as a reliable estimate of real-world performance.

The decision-region plot shows the regions in scaled CGPA-IQ feature space assigned to each class by the trained logistic regression classifier, alongside the training observations. It visualizes the classifier's learned linear decision boundary for these two inputs; it does not establish that the relationship is suitable for real placement decisions.

## Model export
The notebook serializes `clf` using `pickle.dump(clf, open('model.pkl', 'wb'))`. This stores the fitted classifier so it can be loaded later in a compatible Python environment. The exported file contains the classifier only, not the fitted `StandardScaler`; raw CGPA and IQ inputs must be transformed using the same fitted scaler before being passed to the classifier. Pickle files should only be loaded from trusted sources.

## Limitations
- The dataset is small and educational, with only two input features.
- The target and features may not represent the many factors relevant to real placement outcomes.
- The small unseeded test split makes accuracy variable and imprecise.
- No cross-validation, model tuning, or broader validation is included in this intentionally simple workflow.
- The pickle export omits the fitted scaler, so it is not a complete raw-input prediction artifact by itself.
