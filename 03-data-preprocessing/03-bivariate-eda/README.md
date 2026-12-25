# Bivariate and Multivariate Exploratory Data Analysis

## Project overview
This project demonstrates how to explore relationships between variables using four local datasets: Titanic, Tips, Flights, and Iris. It builds on the earlier data-understanding and univariate modules by focusing on variable combinations, grouped summaries, multivariate visual encodings, and time-based patterns.

## Objectives
- Distinguish univariate, bivariate, and multivariate analysis.
- Select visualizations that fit numerical and categorical variable combinations.
- Interpret grouped summaries, distributions, cross-tabulations, and time-based tables carefully.
- Treat visible associations as exploratory evidence, not proof of causation.

## Variable combinations
- **Numerical–numerical:** scatter plots show paired observations and possible trends.
- **Numerical–categorical:** bar plots summarize numerical values by category; box plots and KDE curves compare distributions across categories.
- **Categorical–categorical:** cross-tabulations show category counts; heatmaps and cluster maps visualize the resulting numerical tables.
- **Multivariate visualization:** scatter plot encodings and pair plots display several variables in one view.
- **Time-based data:** grouped yearly totals, line plots, and year-by-month heatmaps show ordered trends and recurring seasonal patterns.

## Techniques covered
The notebook uses scatter plots with hue, style, and size; bar plots with grouped means and uncertainty intervals; box plots; KDE curves; `pd.crosstab()` counts and row-normalized percentages; heatmaps; clustermaps; Iris pair plots; `groupby()` and `reset_index()`; and a year-by-month `pivot_table()` with a line plot and heatmap.

## Dataset inventory and sources

| File | Description | Source |
| --- | --- | --- |
| [`train.csv`](data/train.csv) | Titanic passenger records with class, age, sex, fare, embarkation, and survival fields | [CampusX day 21 dataset](https://raw.githubusercontent.com/campusx-official/100-days-of-machine-learning/main/day21-bivariate-analysis/train.csv) |
| [`tips.csv`](data/tips.csv) | Restaurant bills, tips, party size, and dining categories | [Seaborn tips dataset](https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv) |
| [`flights.csv`](data/flights.csv) | Monthly passenger totals by year | [Seaborn flights dataset](https://raw.githubusercontent.com/mwaskom/seaborn-data/master/flights.csv) |
| [`iris.csv`](data/iris.csv) | Iris measurements and species labels | [Seaborn Iris dataset](https://raw.githubusercontent.com/mwaskom/seaborn-data/master/iris.csv) |

All files are stored locally; notebook execution does not require downloading datasets. Titanic data is from the public [CampusX repository](https://github.com/campusx-official/100-days-of-machine-learning/tree/main/day21-bivariate-analysis). The other three files are from the public [Seaborn dataset repository](https://github.com/mwaskom/seaborn-data).

## Project structure

```text
03-bivariate-eda/
├── README.md
├── bivariate_eda.ipynb
└── data/
    ├── train.csv
    ├── tips.csv
    ├── flights.csv
    └── iris.csv
```

## Libraries and execution
The notebook uses NumPy, pandas, Matplotlib, and Seaborn. Seaborn's hierarchical `clustermap` also requires SciPy, which is already included in the repository requirements. Install the existing project dependencies, or install the notebook libraries and Jupyter directly:

```bash
python -m pip install numpy pandas matplotlib seaborn scipy jupyter
python -m jupyter notebook bivariate_eda.ipynb
```

Run Jupyter from this project directory so all dataset paths resolve relative to `data/`. Execute cells from top to bottom.

## Scope boundaries
This is exploratory analysis. It does not perform feature selection, feature engineering, imputation, outlier removal, hypothesis testing, causal inference, model training, or model evaluation. Heatmaps and clusters reflect the counts or values supplied to them; visual patterns do not establish causes.
