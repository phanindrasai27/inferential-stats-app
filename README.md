# inferential-stats-app

A Streamlit page for running three common statistical tests on a CSV you
upload: an independent samples t-test, a one-way ANOVA and a chi-square test
of independence. It is for a quick look at a tidy dataset without writing the
test code yourself.

## Requirements

- Python 3.12, the version the app and its tests were run on, because scipy 1.18 needs 3.12 or newer

## Setup

```bash
pip install -r requirements.txt
streamlit run app.py
```

Streamlit prints a local address (by default http://localhost:8501).

## Usage

1. Open the page and upload a CSV file. One row per observation, with a header
   row.
2. Pick a test:
   - **Independent Samples t-test** - pick two numeric columns. The page shows
     the t statistic and the p value, and when the result is significant it
     also shows the mean of each column.
   - **One-way ANOVA** - pick a grouping column and then one numeric column to
     compare across those groups. The page shows the F statistic, the p value,
     and, when the result is significant, the mean of the chosen column within
     each group.
   - **Chi-Square Test** - pick two categorical columns. The page builds the
     contingency table, then shows the chi-square statistic and p value.
3. Read the result on the page. Nothing is written back to your file.

The p-value wording on the page uses 0.01 and 0.05 as cut-offs; it is a plain
reading of the number, not a substitute for deciding what your data supports.

## Tests

```bash
pip install -r requirements.txt -r requirements-dev.txt
python -m pytest -q
```

CI runs the same command on Python 3.12 for pushes to `main` and for pull requests.

## Layout

- `app.py` - the Streamlit page
- `stats_tests.py` - CSV loading and the three statistical tests
- `tests/` - tests for `stats_tests.py`

## Limits

- The CSV must be tidy: numeric columns for the t-test and ANOVA, categorical
  columns for the chi-square test. The page does not clean or reshape data.
- Groups are taken as they appear in the file; no missing-value handling is
  done beyond what pandas and scipy do by default.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).
