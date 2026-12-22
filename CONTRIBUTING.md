# Contributing

A Streamlit page that runs three statistical tests on an uploaded CSV:
independent samples t-test, one-way ANOVA and chi-square. Bug reports and
small, focused pull requests are welcome.

## Getting set up

1. Fork the repository and clone your fork.
2. Install the dependencies:

   ```bash
   pip install -r requirements.txt -r requirements-dev.txt
   ```

3. Run the tests:

   ```bash
   python -m pytest -q
   ```

4. Run the app:

   ```bash
   streamlit run app.py
   ```

## What a pull request should contain

- One change, described in the pull request body: what it changes and why.
- A test in `tests/` for any change to `stats_tests.py`.
- The tests passing locally. CI runs the same command on Python 3.10.
- No new dependency unless the change needs it; say why in the pull request.

## Review

This is a personal project, so review happens when time allows. There is no
guaranteed turnaround.

## Scope

The app assumes a tidy CSV: one row per observation, numeric columns for the
t-test and ANOVA, categorical columns for the chi-square test. It does not
clean or reshape data.
