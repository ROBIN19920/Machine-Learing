# Introduction to Feature Engineering

## Introduction
A **feature** is an input variable used by a machine-learning model to make a prediction. Features may come directly from a source dataset or be derived from raw information. For example, an observation about a passenger might include age, fare, and passenger class as model inputs.

**Feature engineering** is the process of creating, transforming, or organizing features so the information is represented in a form suitable for a learning algorithm. A model uses those feature values to learn patterns and produce predictions. The same underlying information can be represented in different ways, and the representation can affect which patterns a model can learn.

```mermaid
flowchart LR
  A[Problem and raw data] --> B[Understand data and existing features]
  B --> C[Identify quality or representation issues]
  C --> D[Create or transform candidate features]
  D --> E[Evaluate model with suitable data and metrics]
  E -->|Useful representation| F[Document and retain features]
  E -->|Needs revision| B
  F --> G[Model predictions]
```

The workflow is iterative: a candidate representation is evaluated, and it may be revised if it does not help the task or makes the model harder to use.

## Why feature engineering matters
Raw data is collected for many purposes and may not directly match the inputs an algorithm can use. Dates, text labels, measurements with very different scales, and incomplete values may need an appropriate representation. Useful features can make relevant structure easier for a model to learn. Irrelevant, noisy, or poorly represented inputs can obscure useful patterns, add complexity, or lead to weaker predictions.

Domain knowledge helps determine what values mean and which transformations are sensible. For example, the difference between a date of birth and an event date can represent age at the event, while treating an identifier as a measured quantity would usually be misleading. These choices are hypotheses about representation and should be evaluated with the data and task in mind.

## A feature engineering workflow

1. **Understand the problem and available data.** Clarify what is being predicted, what information is available at prediction time, and what each field means.
2. **Inspect existing features.** Review columns, data types, ranges, categories, and missingness to understand current representations.
3. **Identify quality and representation issues.** Look for values that are incomplete, inconsistent, encoded in a form the model cannot use directly, or difficult to interpret.
4. **Consider candidate changes.** Use domain knowledge to decide whether a transformation, extraction, or constructed feature could represent useful information.
5. **Apply suitable techniques.** Keep the transformation understandable and reproducible, and ensure it uses only information available for the intended prediction.
6. **Evaluate the resulting features.** Compare model behavior using appropriate validation data and task-relevant metrics. Retain a change only when evidence supports it and its costs are acceptable.

## Feature engineering, feature extraction, and feature selection
These terms are related, but they describe different actions.

| Concept | What it does | Result | Example |
| --- | --- | --- | --- |
| Feature engineering | Creates or transforms features using existing data and domain understanding | A changed or expanded set of model inputs | Derive age from date of birth and an observation date |
| Feature extraction | Derives a new representation from existing data, often by summarizing or transforming its information | New features or a compact representation | Extract year, month, and day as separate date features |
| Feature selection | Chooses a useful subset from existing features | Fewer retained input columns, without creating new ones | Keep relevant columns and exclude an identifier that does not carry predictive meaning |

Feature extraction can be one part of a broader feature engineering workflow. Feature selection differs because it chooses among available inputs rather than creating a new representation.

## Conceptual examples
The following examples illustrate possible changes in representation; they are not implementations or claims that a particular change will improve a model.

- **Dates:** A date can be represented by separate day, month, and year values when those parts are relevant to the task.
- **Categorical information:** Labels such as a product type or region may need to be represented numerically before an algorithm can use them.
- **Age:** A date of birth combined with an observation date can be expressed as age at that time, which may be more meaningful than the original date alone.
- **Combined numerical values:** Existing columns such as total distance and travel time could be combined into an average speed when that quantity matches the problem.
- **Scaling:** Numerical measurements with very different ranges can be rescaled so their magnitudes are more comparable for algorithms that are sensitive to feature scale.

## Common feature engineering categories
The following categories provide a map for practical topics that can be developed in later modules:

- **Missing-value handling:** Represent or address fields for which observations are absent.
- **Categorical feature encoding:** Convert category labels into a model-compatible representation.
- **Feature scaling and normalization:** Adjust numerical ranges or scales while preserving useful information.
- **Feature transformation:** Change a variable's representation, for example to express a different scale or shape.
- **Feature construction:** Combine or derive values from existing features using a meaningful rule.
- **Feature extraction:** Produce a new representation from existing raw or structured information.
- **Feature selection:** Retain a useful subset of the available features.
- **Date and time feature engineering:** Derive calendar or elapsed-time information from timestamps.
- **Handling skewed numerical features:** Consider whether a transformed representation is more suitable when values are concentrated with a long tail.

These categories overlap in a workflow, but the appropriate technique depends on the data, the algorithm, and the prediction task.

## Feature representation and model performance
Algorithms respond differently to feature representations. A method based on distances can be affected by feature scales, while a model with a different learning rule may respond differently to the same transformation. A feature that is useful for one task or algorithm may add noise or complexity for another.

Feature changes should therefore be evaluated rather than assumed to help. Use data separation and appropriate metrics to compare candidate representations. A transformation that learns values from data, such as scaling parameters or an imputation value, should be fitted using training data only and then applied to validation or test data. Fitting it using held-out observations leaks information about those observations into the training process and can make evaluation misleading.

## Important considerations
- **Domain knowledge:** Confirm that a feature has a meaningful interpretation for the problem.
- **Data quality:** Check source values and assumptions before deriving new information.
- **Interpretability:** Prefer representations whose effect can be explained when clarity matters.
- **Reproducibility:** Record and consistently apply transformations used to create model inputs.
- **Data leakage:** Use only information available at prediction time and fit data-dependent transformations on training data.
- **Avoiding unnecessary features:** Extra inputs can add noise, storage, maintenance, or interpretation costs without improving the task.
- **Evaluation:** Assess changes with validation data and metrics appropriate to the prediction objective.

## Summary
Feature engineering creates or transforms model inputs to represent useful information. It matters because models learn from the features they receive, not from an analyst's unstated intent about the raw data. Its main categories include handling missing values, encoding categories, scaling and transforming values, constructing or extracting features, selecting features, working with date and time information, and considering skewed numerical values. Feature engineering is part of the modeling workflow and should be guided by domain understanding, reproducibility, leakage prevention, and evaluation. Practical techniques can build on this foundation in subsequent modules.
