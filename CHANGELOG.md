# Changelog

All notable changes to this project are recorded here. The format follows
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and the project uses
[Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

### Added

- Tests for the three statistical tests, the ANOVA group means and the CSV
  loader, run by CI on pushes to `main` and on pull requests.
- Contributor guide, issue template, pull request template and this changelog.
- Weekly dependency update pull requests for pip and GitHub Actions.

### Fixed

- `requirements.txt` pinned `scipy==1.7.1`. That release exists, but it
  declares `Requires-Python >=3.7,<3.10` and ships no wheel for Python 3.10,
  so the documented install could not succeed on the Python 3.10 environment
  the app is used with (https://pypi.org/project/scipy/1.7.1/). The
  dependencies are now pinned to versions that install together on Python 3.10.
- Removed the `pip==23.2.1` pin from `requirements.txt`; the install step
  upgrades pip instead of pinning the installer itself.
- The ANOVA tab accepted several outcome columns, tested only the first, and
  then printed whole-column means labelled as group means; with three columns
  and two groups it also crashed. It now takes one grouping column and one
  outcome column, reports the mean of that outcome within each group, and
  calls the difference significant at `p < 0.05`, which is what the page and
  the README already said.
- The ANOVA tab offered every column except the grouping one as the outcome, so
  a text column could be picked and the tab died with an uncaught `TypeError`
  from `f_oneway`. Only numeric columns are offered now, and a file with no
  numeric column left shows a message instead of failing.
- The page test ran with no file uploaded, so it never reached the ANOVA branch
  and passed against the broken tab as well. It now runs the page on a small
  CSV, selects One-way ANOVA, checks that a text column is not offered, and
  checks the mean of each group.

### Changed

- The statistical functions moved from `app.py` into `stats_tests.py` so they
  can be tested without Streamlit, and the page itself moved into `render()` so
  a test can run it on a known CSV.
