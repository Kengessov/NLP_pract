# NOTEBOOK_INVENTORY

_Generated 2026-11-15 23:43. Static JSON analysis of the primary notebooks only; nothing was executed. `.ipynb_checkpoints` and `__MACOSX` ignored._

## Overview

| lang | model | stage1 | stage2 | status | python | issues |
|---|---|---|---|---|---|---|
| KK | M1 | yes | yes | EXECUTED (stored outputs present) | 3.13.9 | 9 |
| KK | M2 | yes | yes | EXECUTED (stored outputs present) | 3.13.9 | 9 |
| KK | M3 | yes | yes | NOT EXECUTED (no stored outputs) | - | 10 |
| KK | M4 | yes | yes | EXECUTED WITH ERRORS | 3.11.0rc2 | 12 |
| KK | M5 | yes | yes | NOT EXECUTED (no stored outputs) | - | 13 |
| RU | M1 | yes | yes | NOT EXECUTED (no stored outputs) | - | 9 |
| RU | M2 | yes | yes | NOT EXECUTED (no stored outputs) | - | 9 |
| RU | M3 | yes | yes | NOT EXECUTED (no stored outputs) | - | 10 |
| RU | M4 | yes | yes | NOT EXECUTED (no stored outputs) | - | 11 |
| RU | M5 | yes | yes | NOT EXECUTED (no stored outputs) | - | 13 |
| EN | M1 | yes | no | NOT EXECUTED (no stored outputs) | - | 7 |
| EN | M2 | yes | no | NOT EXECUTED (no stored outputs) | - | 7 |
| EN | M3 | yes | no | NOT EXECUTED (no stored outputs) | - | 8 |
| EN | M4 | yes | no | NOT EXECUTED (no stored outputs) | - | 9 |
| EN | M5 | yes | no | NOT EXECUTED (no stored outputs) | - | 11 |

## KK / M1 — `Toxicity_Detection/KK/M1_LogisticRegression/M1_LogisticRegression_KK.ipynb`

- Title: M1 — Logistic Regression (TF-IDF) — KK
- Kernel: `python3` | cells: 12 (code 10)
- Stages implemented: Stage 1 = True, Stage 2 = True
- Execution status: **EXECUTED (stored outputs present)** (cells with outputs: 8/10)
- Environment recorded in stored outputs: python 3.13.9, scikit-learn 1.7.2
- Configuration found in code:
  - `LogisticRegression`: LogisticRegression(C=1.0, max_iter=2000, solver="lbfgs", class_weight="balanced", random_state=SEED)
  - `TfidfVectorizer`: TfidfVectorizer(analyzer="word", ngram_range=(1, 2), min_df=2, sublinear_tf=True)
  - `FAST_DEV_RUN`: os.environ.get("FAST_DEV_RUN", "0") == "1"
  - `cosine`: absent
  - `warmup`: absent
  - `clip_grad_norm`: absent
  - `weight_decay`: absent
  - `class_weight`: present
- Output sub-folders: figures, metrics, models, predictions under `<DATA_ROOT>/Toxicity_Detection/KK/M1_LogisticRegression/`
- Metrics stored inside the notebook (HISTORICAL; produced on the legacy split built from the intermediate file; not approved results):

| stage_split | n | macro_f1 |
|---|---|---|
| stage1_val | 1257 | 0.7708 |
| stage1_test | 1257 | 0.7929 |
| stage2_val | 307 | 0.7602 |
| stage2_test | 308 | 0.7382 |

- Detected issues:
  - Hard-coded Windows DATA_ROOT: `C:\Users\n_kengessov\Documents\NLP` (not portable)
  - Source file name contains ` (1)` (browser duplicate suffix) and is hard-coded
  - Requires `Toxicity_Detection/splits/*_ids.csv` + `data_card.json`: **not in archive**
  - Evaluates the **test** split in the same loop as validation (violates 'Test locked until final evaluation')
  - Quality filter uses `confidence != LOW`: a missing confidence would count as clean (master definition: HIGH/MEDIUM only). No effect on current files (0 missing) but the rule is fragile
  - Quality filter applied to Stage 2 only; no Full/Clean evaluation matrix (policy C not implemented)
  - No bootstrap 95% CI
  - No dataset/split hash recorded in run metadata
  - No training/inference time recorded

## KK / M2 — `Toxicity_Detection/KK/M2_LinearSVM/M2_LinearSVM_KK.ipynb`

- Title: M2 — Linear SVM (TF-IDF) — KK
- Kernel: `python3` | cells: 12 (code 10)
- Stages implemented: Stage 1 = True, Stage 2 = True
- Execution status: **EXECUTED (stored outputs present)** (cells with outputs: 8/10)
- Environment recorded in stored outputs: python 3.13.9, scikit-learn 1.7.2
- Configuration found in code:
  - `LinearSVC`: LinearSVC(C=1.0, class_weight="balanced", max_iter=5000, random_state=SEED, dual="auto")
  - `TfidfVectorizer`: TfidfVectorizer(analyzer="word", ngram_range=(1, 2), min_df=2, sublinear_tf=True)
  - `FAST_DEV_RUN`: os.environ.get("FAST_DEV_RUN", "0") == "1"
  - `cosine`: absent
  - `warmup`: absent
  - `clip_grad_norm`: absent
  - `weight_decay`: absent
  - `class_weight`: present
- Output sub-folders: figures, metrics, models, predictions under `<DATA_ROOT>/Toxicity_Detection/KK/M2_LinearSVM/`
- Metrics stored inside the notebook (HISTORICAL; produced on the legacy split built from the intermediate file; not approved results):

| stage_split | n | macro_f1 |
|---|---|---|
| stage1_val | 1257 | 0.7791 |
| stage1_test | 1257 | 0.7898 |
| stage2_val | 307 | 0.7433 |
| stage2_test | 308 | 0.7224 |

- Detected issues:
  - Hard-coded Windows DATA_ROOT: `C:\Users\n_kengessov\Documents\NLP` (not portable)
  - Source file name contains ` (1)` (browser duplicate suffix) and is hard-coded
  - Requires `Toxicity_Detection/splits/*_ids.csv` + `data_card.json`: **not in archive**
  - Evaluates the **test** split in the same loop as validation (violates 'Test locked until final evaluation')
  - Quality filter uses `confidence != LOW`: a missing confidence would count as clean (master definition: HIGH/MEDIUM only). No effect on current files (0 missing) but the rule is fragile
  - Quality filter applied to Stage 2 only; no Full/Clean evaluation matrix (policy C not implemented)
  - No bootstrap 95% CI
  - No dataset/split hash recorded in run metadata
  - No training/inference time recorded

## KK / M3 — `Toxicity_Detection/KK/M3_FastText/M3_FastText_KK.ipynb`

- Title: M3 — FastText (supervised) — KK
- Kernel: `toxicity-m3` | cells: 13 (code 10)
- Stages implemented: Stage 1 = True, Stage 2 = True
- Execution status: **NOT EXECUTED (no stored outputs)** (cells with outputs: 0/10)
- Configuration found in code:
  - `FT_PARAMS`: lr=0.1, epoch=25, wordNgrams=2, dim=100, minCount=2, bucket=200000, loss="softmax", seed=42, thread=1
  - `FAST_DEV_RUN`: os.environ.get("FAST_DEV_RUN", "0") == "1"
  - `cosine`: absent
  - `warmup`: absent
  - `clip_grad_norm`: absent
  - `weight_decay`: absent
  - `class_weight`: absent
- Output sub-folders: figures, metrics, models, predictions under `<DATA_ROOT>/Toxicity_Detection/KK/M3_FastText/`
- Detected issues:
  - Hard-coded Windows DATA_ROOT: `C:\Users\n_kengessov\Documents\NLP` (not portable)
  - Source file name contains ` (1)` (browser duplicate suffix) and is hard-coded
  - Requires `Toxicity_Detection/splits/*_ids.csv` + `data_card.json`: **not in archive**
  - Evaluates the **test** split in the same loop as validation (violates 'Test locked until final evaluation')
  - Quality filter uses `confidence != LOW`: a missing confidence would count as clean (master definition: HIGH/MEDIUM only). No effect on current files (0 missing) but the rule is fragile
  - Quality filter applied to Stage 2 only; no Full/Clean evaluation matrix (policy C not implemented)
  - FastText training uses deterministic minority oversampling; effective vs original counts must be reported
  - No bootstrap 95% CI
  - No dataset/split hash recorded in run metadata
  - No training/inference time recorded

## KK / M4 — `Toxicity_Detection/KK/M4_XLMR_Frozen/M4_XLMR_Frozen_KK.ipynb`

- Title: M4 — XLM-R frozen encoder + linear probe — KK
- Kernel: `python3` | cells: 12 (code 10)
- Stages implemented: Stage 1 = True, Stage 2 = True
- Execution status: **EXECUTED WITH ERRORS** (cells with outputs: 4/10)
- Environment recorded in stored outputs: python 3.11.0rc2, torch 2.15.0+cpu
- Configuration found in code:
  - `LogisticRegression`: LogisticRegression(max_iter=3000, class_weight="balanced", random_state=42)
  - `MAX_LENGTH`: 256
  - `XLMR`: "xlm-roberta-base"
  - `FAST_DEV_RUN`: os.environ.get("FAST_DEV_RUN", "0") == "1"
  - `CPU_CAPS`: CPU_CAPS = {"EN": {"train": 20000, "val": 4000, "test": 4000}, "KK": {"train": None, "val": None, "test": None}, "RU": {"train": None, "val": None, "test": None}}
  - `cosine`: absent
  - `warmup`: absent
  - `clip_grad_norm`: absent
  - `weight_decay`: absent
  - `class_weight`: present
- Output sub-folders: figures, metrics, models, predictions, ../shared_embeddings (language-level cache, outside the M4 folder) under `<DATA_ROOT>/Toxicity_Detection/KK/M4_XLMR_Frozen/`
- Detected issues:
  - Hard-coded Windows DATA_ROOT: `C:\Users\n_kengessov\Documents\NLP` (not portable)
  - Source file name contains ` (1)` (browser duplicate suffix) and is hard-coded
  - Requires `Toxicity_Detection/splits/*_ids.csv` + `data_card.json`: **not in archive**
  - Evaluates the **test** split in the same loop as validation (violates 'Test locked until final evaluation')
  - Quality filter uses `confidence != LOW`: a missing confidence would count as clean (master definition: HIGH/MEDIUM only). No effect on current files (0 missing) but the rule is fragile
  - Quality filter applied to Stage 2 only; no Full/Clean evaluation matrix (policy C not implemented)
  - CPU subsample caps present (resource-limited run; label as capped, not comparable with full-data runs)
  - No OOM recovery (required for 8 GB RTX 5060)
  - No bootstrap 95% CI
  - No dataset/split hash recorded in run metadata
  - No training/inference time recorded
  - Stored output contains errors: NameError — name 'pd' is not defined

## KK / M5 — `Toxicity_Detection/KK/M5_XLMR_LoRA/M5_XLMR_LoRA_KK.ipynb`

- Title: M5 — XLM-R + LoRA fine-tuning — KK
- Kernel: `python3` | cells: 13 (code 10)
- Stages implemented: Stage 1 = True, Stage 2 = True
- Execution status: **NOT EXECUTED (no stored outputs)** (cells with outputs: 0/10)
- Configuration found in code:
  - `LoraConfig`: LoraConfig(task_type=TaskType.SEQ_CLS, r=LORA_R, lora_alpha=LORA_ALPHA, lora_dropout=LORA_DROPOUT, target_modules=["query", "value"], bias="none")
  - `MAX_LENGTH`: 256
  - `BATCH_SIZE`: 16 if DEVICE.type == "cuda" else 8
  - `GRAD_ACCUM`: 2
  - `LR`: 2e-4
  - `EPOCHS`: 1 if FAST_DEV_RUN else 5
  - `XLMR`: "xlm-roberta-base"
  - `LORA_R, LORA_ALPHA, LORA_DROPOUT`: 16, 32, 0.1
  - `FAST_DEV_RUN`: os.environ.get("FAST_DEV_RUN", "0") == "1"
  - `cosine`: present
  - `warmup`: present
  - `clip_grad_norm`: present
  - `weight_decay`: present
  - `class_weight`: absent
- Output sub-folders: figures, metrics, models, predictions under `<DATA_ROOT>/Toxicity_Detection/KK/M5_XLMR_LoRA/`
- Detected issues:
  - Hard-coded Windows DATA_ROOT: `C:\Users\n_kengessov\Documents\NLP` (not portable)
  - Source file name contains ` (1)` (browser duplicate suffix) and is hard-coded
  - Requires `Toxicity_Detection/splits/*_ids.csv` + `data_card.json`: **not in archive**
  - Evaluates the **test** split in the same loop as validation (violates 'Test locked until final evaluation')
  - Quality filter uses `confidence != LOW`: a missing confidence would count as clean (master definition: HIGH/MEDIUM only). No effect on current files (0 missing) but the rule is fragile
  - Quality filter applied to Stage 2 only; no Full/Clean evaluation matrix (policy C not implemented)
  - CPU subsample caps present (resource-limited run; label as capped, not comparable with full-data runs)
  - No OOM recovery (required for 8 GB RTX 5060)
  - No gradient checkpointing option
  - No GradScaler/bf16 in training loop (autocast only used for inference) -> mixed precision not used for training
  - No bootstrap 95% CI
  - No dataset/split hash recorded in run metadata
  - No training/inference time recorded

## RU / M1 — `Toxicity_Detection/RU/M1_LogisticRegression/M1_LogisticRegression_RU.ipynb`

- Title: M1 — Logistic Regression (TF-IDF) — RU
- Kernel: `python3` | cells: 11 (code 9)
- Stages implemented: Stage 1 = True, Stage 2 = True
- Execution status: **NOT EXECUTED (no stored outputs)** (cells with outputs: 0/9)
- Configuration found in code:
  - `LogisticRegression`: LogisticRegression(C=1.0, max_iter=2000, solver="lbfgs", class_weight="balanced", random_state=SEED)
  - `TfidfVectorizer`: TfidfVectorizer(analyzer="word", ngram_range=(1, 2), min_df=2, sublinear_tf=True)
  - `FAST_DEV_RUN`: os.environ.get("FAST_DEV_RUN", "0") == "1"
  - `cosine`: absent
  - `warmup`: absent
  - `clip_grad_norm`: absent
  - `weight_decay`: absent
  - `class_weight`: present
- Output sub-folders: figures, metrics, models, predictions under `<DATA_ROOT>/Toxicity_Detection/RU/M1_LogisticRegression/`
- Detected issues:
  - Hard-coded Windows DATA_ROOT: `C:\Users\n_kengessov\Documents\NLP` (not portable)
  - Source file name contains ` (1)` (browser duplicate suffix) and is hard-coded
  - Requires `Toxicity_Detection/splits/*_ids.csv` + `data_card.json`: **not in archive**
  - Evaluates the **test** split in the same loop as validation (violates 'Test locked until final evaluation')
  - Quality filter uses `confidence != LOW`: a missing confidence would count as clean (master definition: HIGH/MEDIUM only). No effect on current files (0 missing) but the rule is fragile
  - Quality filter applied to Stage 2 only; no Full/Clean evaluation matrix (policy C not implemented)
  - No bootstrap 95% CI
  - No dataset/split hash recorded in run metadata
  - No training/inference time recorded

## RU / M2 — `Toxicity_Detection/RU/M2_LinearSVM/M2_LinearSVM_RU.ipynb`

- Title: M2 — Linear SVM (TF-IDF) — RU
- Kernel: `python3` | cells: 11 (code 9)
- Stages implemented: Stage 1 = True, Stage 2 = True
- Execution status: **NOT EXECUTED (no stored outputs)** (cells with outputs: 0/9)
- Configuration found in code:
  - `LinearSVC`: LinearSVC(C=1.0, class_weight="balanced", max_iter=5000, random_state=SEED, dual="auto")
  - `TfidfVectorizer`: TfidfVectorizer(analyzer="word", ngram_range=(1, 2), min_df=2, sublinear_tf=True)
  - `FAST_DEV_RUN`: os.environ.get("FAST_DEV_RUN", "0") == "1"
  - `cosine`: absent
  - `warmup`: absent
  - `clip_grad_norm`: absent
  - `weight_decay`: absent
  - `class_weight`: present
- Output sub-folders: figures, metrics, models, predictions under `<DATA_ROOT>/Toxicity_Detection/RU/M2_LinearSVM/`
- Detected issues:
  - Hard-coded Windows DATA_ROOT: `C:\Users\n_kengessov\Documents\NLP` (not portable)
  - Source file name contains ` (1)` (browser duplicate suffix) and is hard-coded
  - Requires `Toxicity_Detection/splits/*_ids.csv` + `data_card.json`: **not in archive**
  - Evaluates the **test** split in the same loop as validation (violates 'Test locked until final evaluation')
  - Quality filter uses `confidence != LOW`: a missing confidence would count as clean (master definition: HIGH/MEDIUM only). No effect on current files (0 missing) but the rule is fragile
  - Quality filter applied to Stage 2 only; no Full/Clean evaluation matrix (policy C not implemented)
  - No bootstrap 95% CI
  - No dataset/split hash recorded in run metadata
  - No training/inference time recorded

## RU / M3 — `Toxicity_Detection/RU/M3_FastText/M3_FastText_RU.ipynb`

- Title: M3 — FastText (supervised) — RU
- Kernel: `python3` | cells: 12 (code 9)
- Stages implemented: Stage 1 = True, Stage 2 = True
- Execution status: **NOT EXECUTED (no stored outputs)** (cells with outputs: 0/9)
- Configuration found in code:
  - `FT_PARAMS`: lr=0.1, epoch=25, wordNgrams=2, dim=100, minCount=2, bucket=200000, loss="softmax", seed=42, thread=1
  - `FAST_DEV_RUN`: os.environ.get("FAST_DEV_RUN", "0") == "1"
  - `cosine`: absent
  - `warmup`: absent
  - `clip_grad_norm`: absent
  - `weight_decay`: absent
  - `class_weight`: absent
- Output sub-folders: figures, metrics, models, predictions under `<DATA_ROOT>/Toxicity_Detection/RU/M3_FastText/`
- Detected issues:
  - Hard-coded Windows DATA_ROOT: `C:\Users\n_kengessov\Documents\NLP` (not portable)
  - Source file name contains ` (1)` (browser duplicate suffix) and is hard-coded
  - Requires `Toxicity_Detection/splits/*_ids.csv` + `data_card.json`: **not in archive**
  - Evaluates the **test** split in the same loop as validation (violates 'Test locked until final evaluation')
  - Quality filter uses `confidence != LOW`: a missing confidence would count as clean (master definition: HIGH/MEDIUM only). No effect on current files (0 missing) but the rule is fragile
  - Quality filter applied to Stage 2 only; no Full/Clean evaluation matrix (policy C not implemented)
  - FastText training uses deterministic minority oversampling; effective vs original counts must be reported
  - No bootstrap 95% CI
  - No dataset/split hash recorded in run metadata
  - No training/inference time recorded

## RU / M4 — `Toxicity_Detection/RU/M4_XLMR_Frozen/M4_XLMR_Frozen_RU.ipynb`

- Title: M4 — XLM-R frozen encoder + linear probe — RU
- Kernel: `python3` | cells: 12 (code 10)
- Stages implemented: Stage 1 = True, Stage 2 = True
- Execution status: **NOT EXECUTED (no stored outputs)** (cells with outputs: 0/10)
- Configuration found in code:
  - `LogisticRegression`: LogisticRegression(max_iter=3000, class_weight="balanced", random_state=42)
  - `MAX_LENGTH`: 256
  - `XLMR`: "xlm-roberta-base"
  - `FAST_DEV_RUN`: os.environ.get("FAST_DEV_RUN", "0") == "1"
  - `CPU_CAPS`: CPU_CAPS = {"EN": {"train": 20000, "val": 4000, "test": 4000}, "KK": {"train": None, "val": None, "test": None}, "RU": {"train": None, "val": None, "test": None}}
  - `cosine`: absent
  - `warmup`: absent
  - `clip_grad_norm`: absent
  - `weight_decay`: absent
  - `class_weight`: present
- Output sub-folders: figures, metrics, models, predictions, ../shared_embeddings (language-level cache, outside the M4 folder) under `<DATA_ROOT>/Toxicity_Detection/RU/M4_XLMR_Frozen/`
- Detected issues:
  - Hard-coded Windows DATA_ROOT: `C:\Users\n_kengessov\Documents\NLP` (not portable)
  - Source file name contains ` (1)` (browser duplicate suffix) and is hard-coded
  - Requires `Toxicity_Detection/splits/*_ids.csv` + `data_card.json`: **not in archive**
  - Evaluates the **test** split in the same loop as validation (violates 'Test locked until final evaluation')
  - Quality filter uses `confidence != LOW`: a missing confidence would count as clean (master definition: HIGH/MEDIUM only). No effect on current files (0 missing) but the rule is fragile
  - Quality filter applied to Stage 2 only; no Full/Clean evaluation matrix (policy C not implemented)
  - CPU subsample caps present (resource-limited run; label as capped, not comparable with full-data runs)
  - No OOM recovery (required for 8 GB RTX 5060)
  - No bootstrap 95% CI
  - No dataset/split hash recorded in run metadata
  - No training/inference time recorded

## RU / M5 — `Toxicity_Detection/RU/M5_XLMR_LoRA/M5_XLMR_LoRA_RU.ipynb`

- Title: M5 — XLM-R + LoRA fine-tuning — RU
- Kernel: `python3` | cells: 13 (code 10)
- Stages implemented: Stage 1 = True, Stage 2 = True
- Execution status: **NOT EXECUTED (no stored outputs)** (cells with outputs: 0/10)
- Configuration found in code:
  - `LoraConfig`: LoraConfig(task_type=TaskType.SEQ_CLS, r=LORA_R, lora_alpha=LORA_ALPHA, lora_dropout=LORA_DROPOUT, target_modules=["query", "value"], bias="none")
  - `MAX_LENGTH`: 256
  - `BATCH_SIZE`: 16 if DEVICE.type == "cuda" else 8
  - `GRAD_ACCUM`: 2
  - `LR`: 2e-4
  - `EPOCHS`: 1 if FAST_DEV_RUN else 5
  - `XLMR`: "xlm-roberta-base"
  - `LORA_R, LORA_ALPHA, LORA_DROPOUT`: 16, 32, 0.1
  - `FAST_DEV_RUN`: os.environ.get("FAST_DEV_RUN", "0") == "1"
  - `cosine`: present
  - `warmup`: present
  - `clip_grad_norm`: present
  - `weight_decay`: present
  - `class_weight`: absent
- Output sub-folders: figures, metrics, models, predictions under `<DATA_ROOT>/Toxicity_Detection/RU/M5_XLMR_LoRA/`
- Detected issues:
  - Hard-coded Windows DATA_ROOT: `C:\Users\n_kengessov\Documents\NLP` (not portable)
  - Source file name contains ` (1)` (browser duplicate suffix) and is hard-coded
  - Requires `Toxicity_Detection/splits/*_ids.csv` + `data_card.json`: **not in archive**
  - Evaluates the **test** split in the same loop as validation (violates 'Test locked until final evaluation')
  - Quality filter uses `confidence != LOW`: a missing confidence would count as clean (master definition: HIGH/MEDIUM only). No effect on current files (0 missing) but the rule is fragile
  - Quality filter applied to Stage 2 only; no Full/Clean evaluation matrix (policy C not implemented)
  - CPU subsample caps present (resource-limited run; label as capped, not comparable with full-data runs)
  - No OOM recovery (required for 8 GB RTX 5060)
  - No gradient checkpointing option
  - No GradScaler/bf16 in training loop (autocast only used for inference) -> mixed precision not used for training
  - No bootstrap 95% CI
  - No dataset/split hash recorded in run metadata
  - No training/inference time recorded

## EN / M1 — `Toxicity_Detection/EN/M1_LogisticRegression/M1_LogisticRegression_EN.ipynb`

- Title: M1 — Logistic Regression (TF-IDF) — EN
- Kernel: `python3` | cells: 10 (code 8)
- Stages implemented: Stage 1 = True, Stage 2 = False
- Execution status: **NOT EXECUTED (no stored outputs)** (cells with outputs: 0/8)
- Configuration found in code:
  - `LogisticRegression`: LogisticRegression(C=1.0, max_iter=2000, solver="lbfgs", class_weight="balanced", random_state=SEED)
  - `TfidfVectorizer`: TfidfVectorizer(analyzer="word", ngram_range=(1, 2), min_df=2, sublinear_tf=True)
  - `FAST_DEV_RUN`: os.environ.get("FAST_DEV_RUN", "0") == "1"
  - `cosine`: absent
  - `warmup`: absent
  - `clip_grad_norm`: absent
  - `weight_decay`: absent
  - `class_weight`: present
- Output sub-folders: figures, metrics, models, predictions under `<DATA_ROOT>/Toxicity_Detection/EN/M1_LogisticRegression/`
- Detected issues:
  - Hard-coded Windows DATA_ROOT: `C:\Users\n_kengessov\Documents\NLP` (not portable)
  - Requires `Toxicity_Detection/splits/*_ids.csv` + `data_card.json`: **not in archive**
  - Evaluates the **test** split in the same loop as validation (violates 'Test locked until final evaluation')
  - Unguarded official Jigsaw test evaluation cell (historical/exploratory; needs explicit authorization)
  - No bootstrap 95% CI
  - No dataset/split hash recorded in run metadata
  - No training/inference time recorded

## EN / M2 — `Toxicity_Detection/EN/M2_LinearSVM/M2_LinearSVM_EN.ipynb`

- Title: M2 — Linear SVM (TF-IDF) — EN
- Kernel: `python3` | cells: 10 (code 8)
- Stages implemented: Stage 1 = True, Stage 2 = False
- Execution status: **NOT EXECUTED (no stored outputs)** (cells with outputs: 0/8)
- Configuration found in code:
  - `LinearSVC`: LinearSVC(C=1.0, class_weight="balanced", max_iter=5000, random_state=SEED, dual="auto")
  - `TfidfVectorizer`: TfidfVectorizer(analyzer="word", ngram_range=(1, 2), min_df=2, sublinear_tf=True)
  - `FAST_DEV_RUN`: os.environ.get("FAST_DEV_RUN", "0") == "1"
  - `cosine`: absent
  - `warmup`: absent
  - `clip_grad_norm`: absent
  - `weight_decay`: absent
  - `class_weight`: present
- Output sub-folders: figures, metrics, models, predictions under `<DATA_ROOT>/Toxicity_Detection/EN/M2_LinearSVM/`
- Detected issues:
  - Hard-coded Windows DATA_ROOT: `C:\Users\n_kengessov\Documents\NLP` (not portable)
  - Requires `Toxicity_Detection/splits/*_ids.csv` + `data_card.json`: **not in archive**
  - Evaluates the **test** split in the same loop as validation (violates 'Test locked until final evaluation')
  - Unguarded official Jigsaw test evaluation cell (historical/exploratory; needs explicit authorization)
  - No bootstrap 95% CI
  - No dataset/split hash recorded in run metadata
  - No training/inference time recorded

## EN / M3 — `Toxicity_Detection/EN/M3_FastText/M3_FastText_EN.ipynb`

- Title: M3 — FastText (supervised) — EN
- Kernel: `python3` | cells: 11 (code 8)
- Stages implemented: Stage 1 = True, Stage 2 = False
- Execution status: **NOT EXECUTED (no stored outputs)** (cells with outputs: 0/8)
- Configuration found in code:
  - `FT_PARAMS`: lr=0.1, epoch=25, wordNgrams=2, dim=100, minCount=2, bucket=200000, loss="softmax", seed=42, thread=1
  - `FAST_DEV_RUN`: os.environ.get("FAST_DEV_RUN", "0") == "1"
  - `cosine`: absent
  - `warmup`: absent
  - `clip_grad_norm`: absent
  - `weight_decay`: absent
  - `class_weight`: absent
- Output sub-folders: figures, metrics, models, predictions under `<DATA_ROOT>/Toxicity_Detection/EN/M3_FastText/`
- Detected issues:
  - Hard-coded Windows DATA_ROOT: `C:\Users\n_kengessov\Documents\NLP` (not portable)
  - Requires `Toxicity_Detection/splits/*_ids.csv` + `data_card.json`: **not in archive**
  - Evaluates the **test** split in the same loop as validation (violates 'Test locked until final evaluation')
  - Unguarded official Jigsaw test evaluation cell (historical/exploratory; needs explicit authorization)
  - FastText training uses deterministic minority oversampling; effective vs original counts must be reported
  - No bootstrap 95% CI
  - No dataset/split hash recorded in run metadata
  - No training/inference time recorded

## EN / M4 — `Toxicity_Detection/EN/M4_XLMR_Frozen/M4_XLMR_Frozen_EN.ipynb`

- Title: M4 — XLM-R frozen encoder + linear probe — EN
- Kernel: `python3` | cells: 10 (code 8)
- Stages implemented: Stage 1 = True, Stage 2 = False
- Execution status: **NOT EXECUTED (no stored outputs)** (cells with outputs: 0/8)
- Configuration found in code:
  - `LogisticRegression`: LogisticRegression(max_iter=3000, class_weight="balanced", random_state=42)
  - `MAX_LENGTH`: 256
  - `XLMR`: "xlm-roberta-base"
  - `FAST_DEV_RUN`: os.environ.get("FAST_DEV_RUN", "0") == "1"
  - `CPU_CAPS`: CPU_CAPS = {"EN": {"train": 20000, "val": 4000, "test": 4000}, "KK": {"train": None, "val": None, "test": None}, "RU": {"train": None, "val": None, "test": None}}
  - `cosine`: absent
  - `warmup`: absent
  - `clip_grad_norm`: absent
  - `weight_decay`: absent
  - `class_weight`: present
- Output sub-folders: figures, metrics, models, predictions, ../shared_embeddings (language-level cache, outside the M4 folder) under `<DATA_ROOT>/Toxicity_Detection/EN/M4_XLMR_Frozen/`
- Detected issues:
  - Hard-coded Windows DATA_ROOT: `C:\Users\n_kengessov\Documents\NLP` (not portable)
  - Requires `Toxicity_Detection/splits/*_ids.csv` + `data_card.json`: **not in archive**
  - Evaluates the **test** split in the same loop as validation (violates 'Test locked until final evaluation')
  - CPU subsample caps present (resource-limited run; label as capped, not comparable with full-data runs)
  - EN caps apply automatically when CUDA is not found (20,000/4,000/4,000); KK/RU are uncapped
  - No OOM recovery (required for 8 GB RTX 5060)
  - No bootstrap 95% CI
  - No dataset/split hash recorded in run metadata
  - No training/inference time recorded

## EN / M5 — `Toxicity_Detection/EN/M5_XLMR_LoRA/M5_XLMR_LoRA_EN.ipynb`

- Title: M5 — XLM-R + LoRA fine-tuning — EN
- Kernel: `python3` | cells: 11 (code 8)
- Stages implemented: Stage 1 = True, Stage 2 = False
- Execution status: **NOT EXECUTED (no stored outputs)** (cells with outputs: 0/8)
- Configuration found in code:
  - `LoraConfig`: LoraConfig(task_type=TaskType.SEQ_CLS, r=LORA_R, lora_alpha=LORA_ALPHA, lora_dropout=LORA_DROPOUT, target_modules=["query", "value"], bias="none")
  - `MAX_LENGTH`: 256
  - `BATCH_SIZE`: 16 if DEVICE.type == "cuda" else 8
  - `GRAD_ACCUM`: 2
  - `LR`: 2e-4
  - `EPOCHS`: 1 if FAST_DEV_RUN else 5
  - `XLMR`: "xlm-roberta-base"
  - `LORA_R, LORA_ALPHA, LORA_DROPOUT`: 16, 32, 0.1
  - `FAST_DEV_RUN`: os.environ.get("FAST_DEV_RUN", "0") == "1"
  - `cosine`: present
  - `warmup`: present
  - `clip_grad_norm`: present
  - `weight_decay`: present
  - `class_weight`: absent
- Output sub-folders: figures, metrics, models, predictions under `<DATA_ROOT>/Toxicity_Detection/EN/M5_XLMR_LoRA/`
- Detected issues:
  - Hard-coded Windows DATA_ROOT: `C:\Users\n_kengessov\Documents\NLP` (not portable)
  - Requires `Toxicity_Detection/splits/*_ids.csv` + `data_card.json`: **not in archive**
  - Evaluates the **test** split in the same loop as validation (violates 'Test locked until final evaluation')
  - CPU subsample caps present (resource-limited run; label as capped, not comparable with full-data runs)
  - EN caps apply automatically when CUDA is not found (20,000/4,000/4,000); KK/RU are uncapped
  - No OOM recovery (required for 8 GB RTX 5060)
  - No gradient checkpointing option
  - No GradScaler/bf16 in training loop (autocast only used for inference) -> mixed precision not used for training
  - No bootstrap 95% CI
  - No dataset/split hash recorded in run metadata
  - No training/inference time recorded

## Cross-language consistency

- **M1**: hyper-parameters identical in all languages.
- **M2**: hyper-parameters identical in all languages.
- **M3**: hyper-parameters identical in all languages.
- **M4**: hyper-parameters identical in all languages.
- **M5**: hyper-parameters identical in all languages.

### Code differences vs KK (language token normalised; first 12 lines each)

<details><summary>M1: KK vs RU — 38 differing lines</summary>

```text
-LANG = "<LANG>"            # EN | <LANG> | RU
+LANG = "<LANG>"            # EN | KK | <LANG>
-# Smoke-test switch: FAST_DEV_RUN=1 (environment variable) trains on a tiny
+# Smoke-test switch: FAST_DEV_<LANG>N=1 (environment variable) trains on a tiny
-FAST_DEV_RUN = os.environ.get("FAST_DEV_RUN", "0") == "1"
+FAST_DEV_<LANG>N = os.environ.get("FAST_DEV_<LANG>N", "0") == "1"
-print(f"LANG=<LANG> | MODEL=M1 (M1_LogisticRegression) | SEED=42 | FAST_DEV_RUN={FAST_DEV_RUN}")
+print(f"LANG=<LANG> | MODEL=M1 (M1_LogisticRegression) | SEED=42 | FAST_DEV_<LANG>N={FAST_DEV_<LANG>N}")
-STAGE2_LABELS = ["INSULT", "HATE", "THREAT"]  # encoded 0 / 1 / 2 (<LANG> & RU only)
-RUN_RECORDS = []
+STAGE2_LABELS = ["INSULT", "HATE", "THREAT"]  # encoded 0 / 1 / 2 (KK & <LANG> only)
+<LANG>N_RECORDS = []
```
</details>

<details><summary>M1: KK vs EN — 52 differing lines</summary>

```text
-LANG = "<LANG>"            # EN | <LANG> | RU
+LANG = "<LANG>"            # <LANG> | KK | RU
-STAGE2_LABELS = ["INSULT", "HATE", "THREAT"]  # encoded 0 / 1 / 2 (<LANG> & RU only)
+STAGE2_LABELS = ["INSULT", "HATE", "THREAT"]  # encoded 0 / 1 / 2 (KK & RU only)
-df = pd.read_csv(DATA_ROOT / "KZ" / "kz_toxicity_merged (1).tsv", sep="\t", encoding="utf-8-sig")
-ID_COL, TEXT_COL = "sample_id", "text"
+SIX = ["toxic", "severe_toxic", "obscene", "threat", "insult", "identity_hate"]
+df = pd.read_csv(DATA_ROOT / "<LANG>G" / "train.csv")
+ID_COL, TEXT_COL = "id", "comment_text"
-df["y"] = (df["gold_binary_label"] == "TOXIC").astype(int)
-print("<LANG> gold rows:", len(df))
+df["y"] = (df[SIX].sum(axis=1) > 0).astype(int)   # any_of_six rule
```
</details>

<details><summary>M2: KK vs RU — 38 differing lines</summary>

```text
-LANG = "<LANG>"            # EN | <LANG> | RU
+LANG = "<LANG>"            # EN | KK | <LANG>
-# Smoke-test switch: FAST_DEV_RUN=1 (environment variable) trains on a tiny
+# Smoke-test switch: FAST_DEV_<LANG>N=1 (environment variable) trains on a tiny
-FAST_DEV_RUN = os.environ.get("FAST_DEV_RUN", "0") == "1"
+FAST_DEV_<LANG>N = os.environ.get("FAST_DEV_<LANG>N", "0") == "1"
-print(f"LANG=<LANG> | MODEL=M2 (M2_LinearSVM) | SEED=42 | FAST_DEV_RUN={FAST_DEV_RUN}")
+print(f"LANG=<LANG> | MODEL=M2 (M2_LinearSVM) | SEED=42 | FAST_DEV_<LANG>N={FAST_DEV_<LANG>N}")
-STAGE2_LABELS = ["INSULT", "HATE", "THREAT"]  # encoded 0 / 1 / 2 (<LANG> & RU only)
-RUN_RECORDS = []
+STAGE2_LABELS = ["INSULT", "HATE", "THREAT"]  # encoded 0 / 1 / 2 (KK & <LANG> only)
+<LANG>N_RECORDS = []
```
</details>

<details><summary>M2: KK vs EN — 52 differing lines</summary>

```text
-LANG = "<LANG>"            # EN | <LANG> | RU
+LANG = "<LANG>"            # <LANG> | KK | RU
-STAGE2_LABELS = ["INSULT", "HATE", "THREAT"]  # encoded 0 / 1 / 2 (<LANG> & RU only)
+STAGE2_LABELS = ["INSULT", "HATE", "THREAT"]  # encoded 0 / 1 / 2 (KK & RU only)
-df = pd.read_csv(DATA_ROOT / "KZ" / "kz_toxicity_merged (1).tsv", sep="\t", encoding="utf-8-sig")
-ID_COL, TEXT_COL = "sample_id", "text"
+SIX = ["toxic", "severe_toxic", "obscene", "threat", "insult", "identity_hate"]
+df = pd.read_csv(DATA_ROOT / "<LANG>G" / "train.csv")
+ID_COL, TEXT_COL = "id", "comment_text"
-df["y"] = (df["gold_binary_label"] == "TOXIC").astype(int)
-print("<LANG> gold rows:", len(df))
+df["y"] = (df[SIX].sum(axis=1) > 0).astype(int)   # any_of_six rule
```
</details>

<details><summary>M3: KK vs RU — 44 differing lines</summary>

```text
-# fasttext is provided by the frozen kernel (fasttext-wheel 0.9.2), verified
-# working with numpy 2.4.6 (train + predict); do NOT auto-install anything here.
-try:
-    import fasttext  # noqa: F401
-    print("fasttext already available in kernel (fasttext-wheel 0.9.2) - no install needed")
-except ImportError:
-    import sys, subprocess
-    subprocess.run([sys.executable, "-m", "pip", "install", "fasttext-wheel"], check=True)
-LANG = "<LANG>"            # EN | <LANG> | RU
+LANG = "<LANG>"            # EN | KK | <LANG>
-# Smoke-test switch: FAST_DEV_RUN=1 (environment variable) trains on a tiny
+# Smoke-test switch: FAST_DEV_<LANG>N=1 (environment variable) trains on a tiny
```
</details>

<details><summary>M3: KK vs EN — 65 differing lines</summary>

```text
-# fasttext is provided by the frozen kernel (fasttext-wheel 0.9.2), verified
-# working with numpy 2.4.6 (train + predict); do NOT auto-install anything here.
-try:
-    import fasttext  # noqa: F401
-    print("fasttext already available in kernel (fasttext-wheel 0.9.2) - no install needed")
-except ImportError:
-    import sys, subprocess
-    subprocess.run([sys.executable, "-m", "pip", "install", "fasttext-wheel"], check=True)
-LANG = "<LANG>"            # EN | <LANG> | RU
+LANG = "<LANG>"            # <LANG> | KK | RU
-STAGE2_LABELS = ["INSULT", "HATE", "THREAT"]  # encoded 0 / 1 / 2 (<LANG> & RU only)
+STAGE2_LABELS = ["INSULT", "HATE", "THREAT"]  # encoded 0 / 1 / 2 (KK & RU only)
```
</details>

<details><summary>M4: KK vs RU — 38 differing lines</summary>

```text
-LANG = "<LANG>"            # EN | <LANG> | RU
+LANG = "<LANG>"            # EN | KK | <LANG>
-# Smoke-test switch: FAST_DEV_RUN=1 (environment variable) trains on a tiny
+# Smoke-test switch: FAST_DEV_<LANG>N=1 (environment variable) trains on a tiny
-FAST_DEV_RUN = os.environ.get("FAST_DEV_RUN", "0") == "1"
+FAST_DEV_<LANG>N = os.environ.get("FAST_DEV_<LANG>N", "0") == "1"
-print(f"LANG=<LANG> | MODEL=M4 (M4_XLMR_Frozen) | SEED=42 | FAST_DEV_RUN={FAST_DEV_RUN}")
+print(f"LANG=<LANG> | MODEL=M4 (M4_XLMR_Frozen) | SEED=42 | FAST_DEV_<LANG>N={FAST_DEV_<LANG>N}")
-    print("NOTE: CUDA unavailable (CPU torch build). Subsample caps / FAST_DEV_RUN are provided;")
+    print("NOTE: CUDA unavailable (CPU torch build). Subsample caps / FAST_DEV_<LANG>N are provided;")
-STAGE2_LABELS = ["INSULT", "HATE", "THREAT"]  # encoded 0 / 1 / 2 (<LANG> & RU only)
-RUN_RECORDS = []
```
</details>

<details><summary>M4: KK vs EN — 54 differing lines</summary>

```text
-LANG = "<LANG>"            # EN | <LANG> | RU
+LANG = "<LANG>"            # <LANG> | KK | RU
-STAGE2_LABELS = ["INSULT", "HATE", "THREAT"]  # encoded 0 / 1 / 2 (<LANG> & RU only)
+STAGE2_LABELS = ["INSULT", "HATE", "THREAT"]  # encoded 0 / 1 / 2 (KK & RU only)
-df = pd.read_csv(DATA_ROOT / "KZ" / "kz_toxicity_merged (1).tsv", sep="\t", encoding="utf-8-sig")
-ID_COL, TEXT_COL = "sample_id", "text"
+SIX = ["toxic", "severe_toxic", "obscene", "threat", "insult", "identity_hate"]
+df = pd.read_csv(DATA_ROOT / "<LANG>G" / "train.csv")
+ID_COL, TEXT_COL = "id", "comment_text"
-df["y"] = (df["gold_binary_label"] == "TOXIC").astype(int)
-print("<LANG> gold rows:", len(df))
+df["y"] = (df[SIX].sum(axis=1) > 0).astype(int)   # any_of_six rule
```
</details>

<details><summary>M5: KK vs RU — 40 differing lines</summary>

```text
-LANG = "<LANG>"            # EN | <LANG> | RU
+LANG = "<LANG>"            # EN | KK | <LANG>
-# Smoke-test switch: FAST_DEV_RUN=1 (environment variable) trains on a tiny
+# Smoke-test switch: FAST_DEV_<LANG>N=1 (environment variable) trains on a tiny
-FAST_DEV_RUN = os.environ.get("FAST_DEV_RUN", "0") == "1"
+FAST_DEV_<LANG>N = os.environ.get("FAST_DEV_<LANG>N", "0") == "1"
-print(f"LANG=<LANG> | MODEL=M5 (M5_XLMR_LoRA) | SEED=42 | FAST_DEV_RUN={FAST_DEV_RUN}")
+print(f"LANG=<LANG> | MODEL=M5 (M5_XLMR_LoRA) | SEED=42 | FAST_DEV_<LANG>N={FAST_DEV_<LANG>N}")
-    print("NOTE: CUDA unavailable (CPU torch build). Subsample caps / FAST_DEV_RUN are provided;")
+    print("NOTE: CUDA unavailable (CPU torch build). Subsample caps / FAST_DEV_<LANG>N are provided;")
-STAGE2_LABELS = ["INSULT", "HATE", "THREAT"]  # encoded 0 / 1 / 2 (<LANG> & RU only)
-RUN_RECORDS = []
```
</details>

<details><summary>M5: KK vs EN — 46 differing lines</summary>

```text
-LANG = "<LANG>"            # EN | <LANG> | RU
+LANG = "<LANG>"            # <LANG> | KK | RU
-STAGE2_LABELS = ["INSULT", "HATE", "THREAT"]  # encoded 0 / 1 / 2 (<LANG> & RU only)
+STAGE2_LABELS = ["INSULT", "HATE", "THREAT"]  # encoded 0 / 1 / 2 (KK & RU only)
-df = pd.read_csv(DATA_ROOT / "KZ" / "kz_toxicity_merged (1).tsv", sep="\t", encoding="utf-8-sig")
-ID_COL, TEXT_COL = "sample_id", "text"
+SIX = ["toxic", "severe_toxic", "obscene", "threat", "insult", "identity_hate"]
+df = pd.read_csv(DATA_ROOT / "<LANG>G" / "train.csv")
+ID_COL, TEXT_COL = "id", "comment_text"
-df["y"] = (df["gold_binary_label"] == "TOXIC").astype(int)
-print("<LANG> gold rows:", len(df))
+df["y"] = (df[SIX].sum(axis=1) > 0).astype(int)   # any_of_six rule
```
</details>
