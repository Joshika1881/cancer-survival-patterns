# Basic Testing Evidence — Han

Date: December 2, 2026

## Test results

All **5 basic tests passed** on the local `Han` branch, based on commit `4b22fd3` with the existing hormone-page changes. The latest `origin/main` (`9176497`) is already included. These results cover the current app; PRs #19–#21 are not merged into this branch.

| Test | Expected result | Result |
|---|---|---|
| Dataset | 4,023 patients, ages 30–69, no missing values | Pass |
| Analysis groups | 616 recorded deaths; positive/negative hormone groups and valid age groups | Pass |
| Homepage | Displays 4,023 patients and ages 30–69 | Pass |
| Analysis pages | All four pages open and display a chart or table without an uncaught error | Pass |
| Interactive filter | Ages 50–59 show 1,390 patients; the comparison table keeps that total when switching to Race | Pass |

The tests use Python's built-in `unittest` and Streamlit's `AppTest`. No extra testing package, API key or account is needed. The four analysis-page checks run inside one test method.

## Run the tests

From the project root, with the app dependencies installed:

```bash
python -m unittest discover -s tests -v
```

For the existing local virtual environment:

```bash
.venv/bin/python -m unittest discover -s tests -v
```

- [Test code](../tests/test_project.py)
- [Saved test output](evidence/test-results.txt)

## Screenshots

The current local app was also opened in Chrome. These screenshots show the homepage and the comparison chart with its counts table.

![Homepage](evidence/homepage.png)

![Hormone comparison and counts table](evidence/hormone-comparison.png)

## Scope and remaining work

This is basic local testing evidence for the course project. It does not verify a public deployment or the complete course rubric. Sai's new class and error-handling changes should be tested after they are available. Rerun these tests after the team's PRs are merged.

The test files and evidence are saved locally; they have not been pushed or merged into GitHub.
