# JOINT_KKRU — experiments that combine Kazakh and Russian

This folder is separate on purpose. Notebooks here **only read** `KZ/`, `RU/` data,
`Toxicity_Detection/splits/` and the KK/RU model results; they write only inside `JOINT_KKRU/`.

| Notebook | What |
|---|---|
| `M8_XLMR_LoRA_KKRU.ipynb` | XLM-R + LoRA trained on KK train + RU train; early stopping on KK val; evaluated on KK test (same rows as M1–M7) and RU test; paired bootstrap vs KK M5 / M7 / M6 and RU M5 |

Kernel: **Python 3.12 (tox-gpu)**. Quick check first: set `FAST_DEV_RUN=1` (env var) or `TRAIN_LANGS = ["KK"]`
(must give ≈ the M5_improved result).

Outputs: `M8_XLMR_LoRA_KKRU/{metrics,predictions,figures,models}`; the key table is
`metrics/m8_vs_existing.csv`.
