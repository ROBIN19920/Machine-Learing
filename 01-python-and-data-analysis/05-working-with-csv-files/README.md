# Working with CSV Files

## Overview
This module demonstrates practical ways to read and inspect comma-separated and tab-separated files with pandas. It uses five original public datasets to show how `read_csv()` options affect parsing, columns, rows, data types, dates, missing values, and memory-friendly chunk processing.

## Learning objectives
- Explain how CSV and TSV files represent tabular records.
- Load local and remote delimited files with `pandas.read_csv()`.
- Handle separators, headers, column names, indexes, selected columns, and selected rows.
- Choose encodings based on the actual file and inspect decoding errors.
- Set data types, parse dates, convert values, and mark missing-value tokens.
- Process a larger file in chunks and understand the implications of skipping malformed records.

## CSV and TSV
CSV means **comma-separated values**: commas separate fields and line breaks separate records. Quoting allows values to contain commas or line breaks without being mistaken for delimiters. TSV means **tab-separated values** and uses tab characters between fields. Both are plain-text formats that are widely used to exchange tabular data and load data into analysis and machine-learning tools.

## Concepts and pandas parameters
The notebook covers local and URL-based `read_csv()` calls; `sep`; `header` and `names`; `index_col`; `usecols`; `skiprows` and `nrows`; `encoding`; `on_bad_lines`; `dtype`; `parse_dates`; `converters`; `na_values`; and `chunksize`. Each example uses the supplied data or a small, clearly identified malformed-row parsing example.

## Dataset inventory

| File | Format and contents | Examples using it |
| --- | --- | --- |
| [`IPL Matches 2008-2020.csv`](data/IPL%20Matches%202008-2020.csv) | 816 IPL match records with 17 columns, including `date`, `team1`, `team2`, and `method` | Column selection, date parsing, team-name conversion, missing markers, and chunked reading |
| [`aug_train.csv`](data/aug_train.csv) | 19,158 rows and 14 HR analytics fields, including `enrollee_id`, `gender`, and `target` | Local and URL loading, header and index options, row and column selection, and explicit data types |
| [`movie_titles_metadata.tsv`](data/movie_titles_metadata.tsv) | 617 tab-separated movie metadata records with six fields and no header row | Separator handling and custom column names |
| [`test.csv`](data/test.csv) | Four data rows with an initial blank line and a header on the next line | `header`, `header=None`, and custom `names` examples |
| [`zomato.csv`](data/zomato.csv) | 9,551 restaurant records with 21 fields | Encoding inspection and Latin-1 reading |

## Project structure

```text
05-working-with-csv-files/
├── README.md
├── working_with_csv.ipynb
└── data/
    ├── IPL Matches 2008-2020.csv
    ├── aug_train.csv
    ├── movie_titles_metadata.tsv
    ├── test.csv
    └── zomato.csv
```

## Libraries and setup
The notebook uses pandas and Python's standard library. NumPy and other analysis packages are not required for these examples. From this directory, install pandas and Jupyter if they are not already available:

```bash
python -m pip install pandas jupyter
```

## Run the notebook
Run Jupyter from this project directory so the relative paths to `data/` resolve:

```bash
python -m jupyter notebook working_with_csv.ipynb
```

Execute the cells from top to bottom. The URL-reading example requires network access; the remaining file examples use the included local datasets.

## Data source attribution
All five datasets are included from the public [`campusx-official/100-days-of-machine-learning`](https://github.com/campusx-official/100-days-of-machine-learning/tree/main/day15%20-%20working%20with%20csv%20files) repository, under its `day15 - working with csv files` directory. The local files are used directly for the notebook examples.
