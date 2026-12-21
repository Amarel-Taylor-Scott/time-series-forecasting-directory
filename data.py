"""Time-Series Forecasting Directory: curated registry.

A catalog of **time-series forecasting** libraries and models: classical &
statistical methods, deep-learning frameworks, and the new wave of pretrained
time-series foundation models.

Each entry records: name, org, category, whether it is open source, its license,
a short note, and a GitHub link. Uncertain licenses/URLs are omitted.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Category(Enum):
    classical_ml = "classical_ml"
    deep_learning = "deep_learning"
    foundation_model = "foundation_model"

    @property
    def label(self) -> str:
        return {
            "classical_ml": "Classical & Statistical",
            "deep_learning": "Deep Learning",
            "foundation_model": "Foundation Models",
        }[self.value]


@dataclass(frozen=True)
class Tool:
    name: str
    org: str
    category: Category
    url: str               # GitHub repo
    open_source: bool
    license: str           # SPDX-ish id, or "Proprietary"
    note: str = ""
    tags: tuple[str, ...] = field(default_factory=tuple)


# ---------------------------------------------------------------------------
# Registry: curated, public time-series forecasting libraries/models (links).
# Licenses verified to best effort; uncertain ones omitted.
# ---------------------------------------------------------------------------
TOOLS: list[Tool] = [
    # --- Classical & statistical ---
    Tool("Prophet", "Meta", Category.classical_ml,
         "https://github.com/facebook/prophet", True, "MIT",
         note="Additive forecasting for business series (trend/seasonality/holidays).",
         tags=("additive", "seasonality", "popular")),
    Tool("StatsForecast", "Nixtla", Category.classical_ml,
         "https://github.com/Nixtla/statsforecast", True, "Apache-2.0",
         note="Fast classical models (ARIMA/ETS/Theta) at scale.",
         tags=("arima", "fast")),
    Tool("sktime", "sktime", Category.classical_ml,
         "https://github.com/sktime/sktime", True, "BSD-3-Clause",
         note="Unified framework for time-series ML, including forecasting.",
         tags=("framework", "sklearn-like")),
    Tool("tslearn", "tslearn", Category.classical_ml,
         "https://github.com/tslearn-team/tslearn", True, "BSD-2-Clause",
         note="Machine learning for time series (DTW, clustering, classification).",
         tags=("dtw", "ml")),
    Tool("pmdarima", "alkaline-ml", Category.classical_ml,
         "https://github.com/alkaline-ml/pmdarima", True, "MIT",
         note="Auto-ARIMA and classical modeling (statsmodels-based).",
         tags=("auto-arima", "statsmodels")),
    Tool("weightfuse", "Amarel-Taylor-Scott", Category.classical_ml,
         "https://github.com/Amarel-Taylor-Scott/weightfuse", True, "MIT",
         note="Fuses recency and residual-stability sample weights for time-ordered forecasting, gated against uniform, single-signal, and permutation-null baselines.",
         tags=("sample-weighting", "recency", "stability", "time-ordered")),
    Tool("driftweight", "Amarel-Taylor-Scott", Category.classical_ml,
         "https://github.com/Amarel-Taylor-Scott/driftweight", True, "MIT",
         note="Recency sample weighting for non-stationary regime drift, calibrated on training folds and validated on held-out chronological splits.",
         tags=("regime-drift", "recency", "sample-weighting", "non-stationary")),
    Tool("MLForecast", "Nixtla", Category.classical_ml,
         "https://github.com/Nixtla/mlforecast", True, "Apache-2.0",
         note="Scalable lag-feature engineering and gradient-boosted tree forecasting for large panels of time series.",
         tags=("gbdt", "lags", "scalable", "tabular")),
    Tool("skforecast", "Joaquin Amat Rodrigo", Category.classical_ml,
         "https://github.com/skforecast/skforecast", True, "BSD-3-Clause",
         note="Recursive, direct, and conformal-interval time-series forecasting built on scikit-learn and gradient-boosting regressors.",
         tags=("scikit-learn", "conformal", "tabular", "backtesting")),
    Tool("River", "River Contributors", Category.classical_ml,
         "https://github.com/online-ml/river", True, "BSD-3-Clause",
         note="Incremental online machine learning and streaming forecasting library with built-in concept and regime-drift detectors.",
         tags=("streaming", "online-ml", "regime-drift", "concept-drift")),
    Tool("ruptures", "Charles Truong", Category.classical_ml,
         "https://github.com/deepcharles/ruptures", True, "BSD-2-Clause",
         note="Offline structural change-point detection and regime segmentation library for non-stationary time-series analysis.",
         tags=("change-point", "regime-detection", "segmentation", "non-stationary")),
    Tool("aeon", "aeon-toolkit", Category.classical_ml,
         "https://github.com/aeon-toolkit/aeon", True, "BSD-3-Clause",
         note="Unified Python toolkit for time-series forecasting, classification, regression, clustering, and change-point detection.",
         tags=("framework", "forecasting", "change-point", "classification")),
    Tool("equity-research-signal-kit", "Amarel-Taylor-Scott", Category.classical_ml,
         "https://github.com/Amarel-Taylor-Scott/equity-research-signal-kit", True, "MIT",
         note="Pure-stdlib quantitative equity signal toolkit (v0.3.0) featuring momentum, insider imbalance, and a Physical-AI 10-tier supply-chain rebound engine.",
         tags=("quantitative", "supply-chain", "physical-ai", "signals")),
    Tool("stocks-return-prediction-v2", "Amarel-Taylor-Scott", Category.classical_ml,
         "https://github.com/Amarel-Taylor-Scott/stocks-return-prediction-v2", True, "MIT",
         note="Leakage-safe expanding-window Rank IC cross-sectional return forecasting pipeline with chronological walk-forward validation.",
         tags=("quantitative", "walk-forward", "rank-ic", "cross-sectional")),

    # --- Deep learning ---
    Tool("NeuralForecast", "Nixtla", Category.deep_learning,
         "https://github.com/Nixtla/neuralforecast", True, "Apache-2.0",
         note="Neural forecasting models (NBEATS/NHITS/TFT/PatchTST).",
         tags=("neural", "nhits")),
    Tool("Darts", "Unit8", Category.deep_learning,
         "https://github.com/unit8co/darts", True, "Apache-2.0",
         note="Forecasting & anomaly detection with one unified API.",
         tags=("unified", "anomaly")),
    Tool("GluonTS", "AWS", Category.deep_learning,
         "https://github.com/awslabs/gluonts", True, "Apache-2.0",
         note="Probabilistic time-series modeling toolkit.",
         tags=("probabilistic", "toolkit")),
    Tool("PyTorch Forecasting", "sktime", Category.deep_learning,
         "https://github.com/sktime/pytorch-forecasting", True, "MIT",
         note="High-level PyTorch models for forecasting (TFT, DeepAR).",
         tags=("pytorch", "tft")),
    Tool("Time-Series-Library (TSLib)", "THUML", Category.deep_learning,
         "https://github.com/thuml/Time-Series-Library", True, "MIT",
         note="PyTorch benchmark and model library covering TimesNet, iTransformer, TimeMixer, PatchTST, and DLinear for forecasting.",
         tags=("pytorch", "itransformer", "timesnet", "benchmark")),
    Tool("AutoGluon-TimeSeries", "AWS", Category.deep_learning,
         "https://github.com/autogluon/autogluon", True, "Apache-2.0",
         note="Automated probabilistic multi-horizon forecasting ensembling statistical, GBDT, deep learning, and Chronos foundation models.",
         tags=("automl", "ensemble", "probabilistic", "chronos")),

    # --- Foundation models ---
    Tool("Chronos", "Amazon", Category.foundation_model,
         "https://github.com/amazon-science/chronos-forecasting", True, "Apache-2.0",
         note="Pretrained, tokenized-series forecasting foundation models.",
         tags=("pretrained", "zero-shot")),
    Tool("TimesFM", "Google", Category.foundation_model,
         "https://github.com/google-research/timesfm", True, "Apache-2.0",
         note="Decoder-only time-series foundation model.",
         tags=("decoder-only", "zero-shot")),
    Tool("uni2ts (Moirai)", "Salesforce", Category.foundation_model,
         "https://github.com/SalesforceAIResearch/uni2ts", True, "Apache-2.0",
         note="Universal time-series forecasting (Moirai) models & training.",
         tags=("moirai", "universal")),
    Tool("Lag-Llama", "Time Series Foundation Models", Category.foundation_model,
         "https://github.com/time-series-foundation-models/lag-llama", True, "Apache-2.0",
         note="Open foundation model for probabilistic forecasting.",
         tags=("probabilistic", "open")),
    Tool("Granite-TSFM (TinyTimeMixers)", "IBM Granite", Category.foundation_model,
         "https://github.com/ibm-granite/granite-tsfm", True, "Apache-2.0",
         note="Compact pretrained time-series foundation models (TTM, PatchTSMixer) for fast zero-shot and few-shot multivariate forecasting.",
         tags=("pretrained", "ttm", "multivariate", "zero-shot")),
    Tool("MOMENT", "Carnegie Mellon AutonLab", Category.foundation_model,
         "https://github.com/moment-timeseries-foundation-model/moment", True, "MIT",
         note="Open family of masked time-series Transformer foundation models supporting zero-shot forecasting, anomaly detection, and imputation.",
         tags=("pretrained", "transformer", "foundation-model", "icml")),
    Tool("TimeCopilot", "TimeCopilot", Category.foundation_model,
         "https://github.com/TimeCopilot/timecopilot", True, "MIT",
         note="Agentic forecasting framework orchestrating time-series foundation models with automated cross-validation and model selection.",
         tags=("agentic", "foundation-models", "orchestration", "forecasting")),
]
