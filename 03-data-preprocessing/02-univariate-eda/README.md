# Univariate Exploratory Data Analysis

## Project overview
This project demonstrates univariate exploratory data analysis (EDA) on the Titanic passenger dataset. It examines one column at a time to describe category frequencies and numeric distributions before preprocessing or model development.

## Objective
EDA is an initial way to learn what a dataset contains and where follow-up investigation may be useful. Univariate analysis focuses on the distribution of a single variable. Bivariate analysis considers two variables, while multivariate analysis considers more than two. This project stays within the univariate scope and does not compare variables against one another.

## Categorical and numerical variables
Categorical variables represent labels or groups, such as `Sex`, `Embarked`, and the coded `Survived` outcome. Numerical variables represent measured quantities or counts. The integer `Pclass` column is treated as categorical because its values identify passenger classes; `SibSp` and `Parch` are discrete counts. Analytical role matters as well as storage dtype.

## Techniques covered
- Frequency tables and normalized percentage distributions.
- Seaborn count plots and a proportional pie chart for categorical variables.
- Mean, median, standard deviation, minimum, maximum, and skewness for numeric variables.
- Histograms and KDE plots for distribution shape.
- Box plots, quartiles, IQR fences, and potential outlier counts.
- A data-driven summary of distributions and preprocessing questions.

The notebook uses `Age`, `Fare`, `SibSp`, and `Parch` as numeric examples, and `Survived`, `Pclass`, `Sex`, and `Embarked` as categorical examples. Missing numeric observations are excluded only from calculations or plots that require observed values; the source DataFrame is not changed. Observations beyond IQR fences are described as potential outliers, not removed records.

## Dataset
The notebook uses the original Titanic `train.csv` file. It is a local copy so the project can run independently of the preceding initial data-understanding module.

## Project structure

```text
02-univariate-eda/
├── README.md
├── univariate_eda.ipynb
└── data/
    └── train.csv
```

## Libraries and execution
The notebook uses pandas, NumPy for quartile calculation, Matplotlib, and Seaborn. Install the required libraries and Jupyter if needed:

```bash
python -m pip install numpy pandas matplotlib seaborn jupyter
python -m jupyter notebook univariate_eda.ipynb
```

Run Jupyter from this project directory; the notebook loads `data/train.csv` through a relative path. Execute cells from top to bottom.

## Scope boundaries
This project examines individual variables only. It does not perform bivariate or multivariate analysis, feature selection, feature engineering, imputation, outlier removal, or model training. Frequency and distribution plots describe the observed data; they do not establish relationships between variables or causal effects. The notebook's summary is generated from the loaded file.

## Dataset source
The included `train.csv` is from the public [`campusx-official/100-days-of-machine-learning`](https://github.com/campusx-official/100-days-of-machine-learning/tree/main/day20-univariate-analysis) repository, in its `day20-univariate-analysis` directory.
