# Initial Data Understanding

## Project overview
This project demonstrates an initial inspection of the Titanic passenger dataset using pandas. It summarizes the dataset's structure, inferred types, missing values, duplicate rows, descriptive statistics, and numerical correlations before any cleaning or modeling decisions are made.

## Objective
The goal is to understand what is present in a dataset before changing it. A first-pass review helps identify data quality questions, understand the scales and distributions of numeric columns, and distinguish observations that need follow-up from conclusions that require later analysis.

## Dataset
The project uses the original Titanic training CSV from the public CampusX repository. The file contains passenger information and the `Survived` target. The notebook computes its dimensions and summaries directly from the local file rather than assuming those values.

## Initial questions
The notebook answers questions such as:

- How many records and columns are present?
- What do records and data types look like across the dataset?
- Which columns have missing values, and how many?
- What do common descriptive statistics say about selected numeric columns?
- Are there exact duplicate rows?
- Which numeric columns have the strongest linear correlation with `Survived`?

## Concepts and pandas methods
The workflow uses `read_csv()`, `shape`, `head()`, `tail()`, `sample()`, `info()`, `dtypes`, `isnull().sum()`, `describe()`, `duplicated()`, `drop_duplicates()` on a temporary copy, and `corr(numeric_only=True)`. The sample uses a fixed random seed for reproducibility. Initial observations are generated from the loaded data in the notebook.

## Project structure

```text
01-initial-data-understanding/
├── README.md
├── initial_data_understanding.ipynb
└── data/
    └── train.csv
```

## Libraries and execution
The notebook uses pandas. NumPy and plotting libraries are not needed for this inspection workflow. From this directory, install pandas and Jupyter if necessary, then start the notebook:

```bash
python -m pip install pandas jupyter
python -m jupyter notebook initial_data_understanding.ipynb
```

The notebook loads `data/train.csv` with a relative path. Run it from this project directory and execute cells from top to bottom.

## Scope boundaries
This is an initial data-understanding workflow. It does not impute or remove missing values, change inferred data types, remove duplicate records from the original DataFrame, engineer features, train a model, or make causal claims from correlations. Correlation is a preliminary description of linear association, not a measure of feature importance or evidence of causation.

## Dataset source
The included `train.csv` comes from the public [`campusx-official/100-days-of-machine-learning`](https://github.com/campusx-official/100-days-of-machine-learning/tree/main/day19-understanding-your-data-descriptive-stats) repository, in its `day19-understanding-your-data-descriptive-stats` directory.
