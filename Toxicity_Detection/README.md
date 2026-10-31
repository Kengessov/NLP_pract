# Multilingual Toxic Comment Detection (Kazakh, Russian, English)

Two-stage toxic-comment classification:

- **Stage 1:** `NON_TOXIC` vs `TOXIC`
- **Stage 2:** toxicity type: `INSULT`, `HATE`, `THREAT` (Kazakh: 3 classes; Russian: insult vs hate; not built for English)

The same family of models is trained for every language on frozen 70/15/15 splits and compared on the same test rows, with bootstrap confidence intervals and paired bootstrap tests.

## Results (stage 1, test macro-F1)

| Language | Test rows | Baseline M1 (TF-IDF + LogReg) | Best model | Best macro-F1 |
| --- | --- | --- | --- | --- |
| Kazakh | 1,889 | 0.793 | M6 ensemble (M2 + M5 + M7) | **0.834** |
| Russian | 2,162 | 0.841 | M8 joint KK + RU | **0.884** |
| English | 23,936 | 0.897 | M5 XLM-R + LoRA | **0.913** |

English M5 reaches 0.820 on the official Jigsaw test set (63,978 rows).

## Models

| ID | Model | Languages |
| --- | --- | --- |
| M1 | TF-IDF (word 1–2 + char 2–5 grams) + logistic regression (**baseline**) | KK, RU, EN |
| M2 | TF-IDF + linear SVM | KK, RU, EN |
| M3 | fastText | KK, RU, EN |
| M4 | frozen `multilingual-e5-base` embeddings + logistic regression | KK, RU, EN |
| M5 | XLM-RoBERTa base + LoRA (r=16, 1.15% of parameters trained) | KK, RU, EN |
| M6 | greedy ensemble of saved model scores | KK |
| M7 | `kaz-roberta-conversational` + LoRA | KK |
| M8 | XLM-RoBERTa base + LoRA trained on Kazakh + Russian together | KK, RU |

## Repository layout

```
toxkit.py              shared code: loading, normalize_text, splits, threshold tuning, metrics, bootstrap
compare_models.py      comparison tables with confidence intervals and paired tests
splits/                frozen split IDs and manifests (label fingerprints)
KK/                    00_SPLITS_KK.ipynb, M1–M7 notebooks and their metrics/predictions/figures
RU/, EN/               M1–M5 notebooks; outputs in <model>/improved/
JOINT_KKRU/            M8 joint Kazakh + Russian model
```

## How to run

1. Kazakh: run `KK/00_SPLITS_KK.ipynb`, then M1–M5 and M7, then M6.
2. Russian and English: M1–M5 in any order.
3. Joint model: `JOINT_KKRU/M8_XLMR_LoRA_KKRU.ipynb`.
4. Compare models:

```
python compare_models.py KK
python compare_models.py RU --sub improved
python compare_models.py EN --sub improved --split official_test
```

Environments:

- Classical models: Python 3.13.
- fastText (M3): Python 3.12.
- Transformers (M4, M5, M7, M8): Python 3.12 with PyTorch (CUDA 12.8), transformers, peft and sentence-transformers.
- Hardware: one RTX 5060 (8 GB).

## Data

Raw data and trained model weights are **not** included in this repository.

- **Kazakh:** comments from public Telegram channels. Labels were made with LLMs and corrected by hand.
- **Russian:** a gold-annotated file.
- **English:** [Jigsaw Toxic Comment Classification](https://www.kaggle.com/c/jigsaw-toxic-comment-classification-challenge).

## Limitations

- Kazakh labels, the test set included, come from LLM-assisted annotation.
- Each model was trained with one seed.
- There is no near-duplicate check across splits yet.
- The Russian set has only 4 threat comments.
