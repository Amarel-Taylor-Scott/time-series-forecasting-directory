---
name: time-series-forecasting-directory
description: Pure-stdlib curated directory and CLI for time-series forecasting libraries, regime-drift sample weighting tools, deep-learning frameworks, and pretrained time-series foundation models.
---

# time-series-forecasting-directory

Use this skill to list, filter (by category or open-source license), search, export, and regenerate the curated directory of time-series forecasting libraries and foundation models (`tsf-dir` / `python3 main.py`).

## Guarantees and Scope

- Pure Python 3.10+ standard library runtime (`argparse`, `csv`, `dataclasses`, `enum`, `json`, `pathlib`): zero third-party runtime dependencies, zero vendored weights, and zero network calls.
- Schema-validated catalog (`data.py`): every `Tool` record specifies `name`, `org`, `category` (`classical_ml`, `deep_learning`, `foundation_model`), `url`, `open_source`, verified `license`, `note`, and `tags`.
- Deterministic `README.md` generation (`report.py` via `python3 main.py generate`) verified in CI via `git diff --exit-code README.md`.

## Deterministic CLI Workflow

```bash
# 1. List all forecasting libraries & models or filter by category
python3 main.py list
python3 main.py list --open-source
python3 main.py list --category classical_ml
python3 main.py list --category foundation_model

# 2. Search across library names, algorithms, and tags
python3 main.py search recency
python3 main.py search probabilistic
python3 main.py stats

# 3. Export machine-readable JSON or CSV
python3 main.py export --format json
python3 main.py export --format csv > /tmp/time_series_forecasting.csv

# 4. Regenerate README.md after updating data.py or report.py and run tests
python3 main.py generate
PYTHONPATH=. python3 -m pytest -q
```

## Continuous `0-100` Analog Confidence Calibration

When storing multi-horizon forecasts, prediction intervals, and regime-drift diagnostics (`weightfuse`, `driftweight`, `StatsForecast`, `Chronos`, `TimesFM`) inside an **Analog `0-100` Org Brain** (`org-brain-generator`), map out-of-sample calibration and inter-model spread onto continuous `0-100%` (`0-100`) Analog Confidence, Signal Strength, Freshness, and Contention levels calibrated around **`70%` (`70/100`) Default Usable Confidence** (`default_usable_confidence_0_100 = 70`), keeping sub-`70%` high-variance horizons retained in the manifold with their exact `0-100` score.

## Reference Files

- Generated catalog overview: [README.md](README.md)
- LLM discovery index: [llms.txt](llms.txt)
- Attribution and prior-art notice: [ATTRIBUTION_AND_PRIOR_ART.md](ATTRIBUTION_AND_PRIOR_ART.md)
- License terms: [LICENSE](LICENSE)
