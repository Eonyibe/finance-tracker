# Smart Finance Tracker — explainable ML portfolio

A local-first personal finance application combining a responsive dashboard, an explainable machine-learning classifier, human review, and reproducible model evaluation. All examples are synthetic and denominated in CAD.

## Run locally

Requires Python 3.10+; no API keys or third-party packages.

```sh
python server.py
```

Open http://127.0.0.1:8000 and select **Load synthetic demo**. Try a merchant description such as "Shell fuel" and select **Suggest category**. Confirm or correct the model suggestion before adding the transaction.

```sh
python -m unittest discover -s tests -v
python evaluate.py
```

## Features

- Monthly income, expenses, budgets, net cash flow and savings rate.
- Category spending bars and CSV import/export (see data/sample_transactions.csv; category is optional on import).
- Multinomial Naive Bayes transaction suggestions with confidence score, token evidence and low-confidence review.
- Statistical anomaly screening and a deterministic, data-grounded insights assistant.
- Browser-local transaction storage; local HTTP server handles inference and analytics.

## Architecture

Browser UI (`app.html`) → loopback JSON endpoints (`server.py`) → trained text classifier (`model.py`) and finance calculations (`finance.py`). The training data is loaded once at startup. The original dependency-free tracker remains in `index.html` as a legacy baseline.

## Model evaluation

48 synthetic training records, eight learned categories; unknown vocabulary falls back to Other. Separate 26-record synthetic holdout includes unfamiliar aliases, ambiguous descriptions and unknown merchants. See `evaluation.txt` for class precision, recall, F1, confusion counts and errors.

- Accuracy: **21/26 (80.8%)**
- Review flags: 19/26; all five errors flagged
- Eight passing unit tests covering predictions, unknown text, money handling, totals, outliers, empty data and exact train/test separation.

This is a deliberately small demonstration, not validation on bank records. The holdout shares vocabulary with training examples, so performance is not representative of real-world generalization. Confidence is not calibrated; frequent reviews expose the trade-off between automation and error risk. Abbreviated merchants and ambiguous payments need better labeled examples. Outliers are statistical flags, not fraud predictions. The insights assistant is rule-based, not an LLM.

## Privacy and limitations

The server binds only to localhost and does not store requests or call external services. Transactions and budgets persist in browser local storage; export backups before clearing it. Do not commit real transactions. No authentication, account synchronization, investment advice, or production deployment is provided. CSV import appends records (re-importing can create duplicates). The legacy tracker uses a separate storage key.

## Portfolio discussion

The project demonstrates data preparation, baseline model design, confidence-based human review, error analysis, deterministic financial computation and testing. Next steps: independent real-world anonymized evaluation, calibration, deduplication, accessible UI testing and optional LLM integration with privacy controls.

Developed with AI coding assistance; review and understand the implementation and evaluation before presenting it as your own work.
