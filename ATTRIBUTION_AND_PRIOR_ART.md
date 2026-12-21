# Attribution, Prior Art, and Originality Notice

This repository contains **original, clean-room Python standard library code and curated catalog metadata** released under the MIT License ([LICENSE](LICENSE)). No third-party forecasting source code, model checkpoints, or benchmark datasets are copied or vendored into this repository; each catalogued library or foundation model remains governed by its own upstream license and trademark terms.

| Concept / Standard Used | Foundational Author(s) / Body | Reference | Our Implementation |
| --- | --- | --- | --- |
| Time-Series Forecasting Method Taxonomy | G. E. P. Box & G. M. Jenkins (1970); R. J. Hyndman & G. Athanasopoulos (*Forecasting: Principles and Practice*) | Classical statistical models vs neural architectures vs zero-shot pretrained foundation models | Three-tier `classical_ml`, `deep_learning`, and `foundation_model` registry taxonomy in `data.py`. |
| Software License Identification | Linux Foundation / SPDX Workgroup | SPDX License List & OSI Open-Source Definition | Verified open-source license metadata (`MIT`, `Apache-2.0`, `BSD-3-Clause`, `BSD-2-Clause`) in `data.py`. |
| Tabular Catalog Serialization | Y. Shafranovich | IETF RFC 4180 (CSV Format) | Deterministic JSON and RFC 4180 CSV export in `main.py` (`cmd_export`). |

Please report any license metadata correction or attribution request via the repository issue tracker.
