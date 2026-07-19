# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Overview

A small analytics project with a data-loading pipeline, an exploratory notebook, and a `models/` directory reserved for dbt models. No test suite, linter, or CI is configured yet, and `models/` is currently empty (dbt has not been initialized there).

## Commands

Install dependencies:
```
pip install -r requirements.txt
```

Run the load pipeline directly:
```
python pipelines/load.py
```

Launch the notebook:
```
jupyter notebook notebooks/explore.ipynb
```

## Architecture

- `pipelines/load.py` — `load_orders()` reads `data/orders.csv` via `csv.DictReader` and returns a list of dicts. This is the single data-access point; other code (including the notebook) should load orders through this function rather than reading the CSV directly.
- `notebooks/explore.ipynb` — adds the repo root to `sys.path` (`sys.path.append('..')`) so it can `from pipelines.load import load_orders`, then loads orders into a pandas DataFrame for analysis (e.g. revenue by product).
- `models/` — reserved for dbt models; empty aside from a `.gitkeep` placeholder. `dbt-core` is listed in `requirements.txt` but no `dbt_project.yml` or profile exists yet.
- `data/orders.csv` — sample orders data (`order_id, customer_id, product, quantity, price, order_date`). This file, and everything else under `data/`, is gitignored — it exists locally but is not tracked or pushed.


## Domain

- Warehouse / dialect: BigQuery Standard SQL.

- Active customer = ordered in the last 90 days.

- Revenue = price × quantity, net of refunds.

- Join orders → customers on `customer_id`, never on email.

- IMPORTANT: never query `prod.*` without a `LIMIT`; explore in `sandbox.*`.
