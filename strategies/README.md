# strategies/ (PRIVATE)

Anything that makes money lives here, never in the public `apex-research` repo.
Uses the public research library (`apexlab`: data, backtest engine, overfitting checks)
as an editable install, so nothing is duplicated.

Setup (run from the apex-stock root):

```bash
py -3.10 -m venv strategies/.venv
strategies/.venv/Scripts/python -m pip install -r strategies/requirements.txt
strategies/.venv/Scripts/python -m pytest strategies -v
```
