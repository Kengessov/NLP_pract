# EXPERIMENT_MATRIX

## Language x model

| lang | model | Stage 1 | Stage 2 | dataset | outputs | notebook status | experiments |
|---|---|---|---|---|---|---|---|
| KK | M1 | available | available | KZ/kz_toxicity_merged (1).tsv (intermediate!) | stageN_pipeline.joblib; metrics/*.json; predictions/*.csv; figures/*.png | EXECUTED | E0,E1,E5,E7,E2,E3 |
| KK | M2 | available | available | KZ/kz_toxicity_merged (1).tsv (intermediate!) | stageN_pipeline.joblib; metrics/*.json; predictions/*.csv; figures/*.png | EXECUTED | E0,E1,E5,E7,E2,E3 |
| KK | M3 | available | available | KZ/kz_toxicity_merged (1).tsv (intermediate!) | stageN_fasttext.bin + ft train files; metrics/*.json; predictions/*.csv; figures/*.png | NOT EXECUTED | E0,E1,E5,E7,E2,E3 |
| KK | M4 | available | available | KZ/kz_toxicity_merged (1).tsv (intermediate!) | cached embeddings (.npy) + LR heads; metrics/*.json; predictions/*.csv; figures/*.png | EXECUTED WITH ERRORS | E0,E1,E5,E7,E2,E3,E6 |
| KK | M5 | available | available | KZ/kz_toxicity_merged (1).tsv (intermediate!) | LoRA adapter per stage + history; metrics/*.json; predictions/*.csv; figures/*.png | NOT EXECUTED | E0,E1,E5,E7,E2,E3,E6 |
| RU | M1 | available | available (THREAT ~unusable) | RU/ru_toxicity_gold_annotation (1).csv | stageN_pipeline.joblib; metrics/*.json; predictions/*.csv; figures/*.png | NOT EXECUTED | E0,E1,E5,E7,E2,E3 |
| RU | M2 | available | available (THREAT ~unusable) | RU/ru_toxicity_gold_annotation (1).csv | stageN_pipeline.joblib; metrics/*.json; predictions/*.csv; figures/*.png | NOT EXECUTED | E0,E1,E5,E7,E2,E3 |
| RU | M3 | available | available (THREAT ~unusable) | RU/ru_toxicity_gold_annotation (1).csv | stageN_fasttext.bin + ft train files; metrics/*.json; predictions/*.csv; figures/*.png | NOT EXECUTED | E0,E1,E5,E7,E2,E3 |
| RU | M4 | available | available (THREAT ~unusable) | RU/ru_toxicity_gold_annotation (1).csv | cached embeddings (.npy) + LR heads; metrics/*.json; predictions/*.csv; figures/*.png | NOT EXECUTED | E0,E1,E5,E7,E2,E3,E6 |
| RU | M5 | available | available (THREAT ~unusable) | RU/ru_toxicity_gold_annotation (1).csv | LoRA adapter per stage + history; metrics/*.json; predictions/*.csv; figures/*.png | NOT EXECUTED | E0,E1,E5,E7,E2,E3,E6 |
| EN | M1 | available | NOT available | ENG/train.csv (+ locked test files) | stageN_pipeline.joblib; metrics/*.json; predictions/*.csv; figures/*.png | NOT EXECUTED | E0,E1,E5,E7,E2,E3 |
| EN | M2 | available | NOT available | ENG/train.csv (+ locked test files) | stageN_pipeline.joblib; metrics/*.json; predictions/*.csv; figures/*.png | NOT EXECUTED | E0,E1,E5,E7,E2,E3 |
| EN | M3 | available | NOT available | ENG/train.csv (+ locked test files) | stageN_fasttext.bin + ft train files; metrics/*.json; predictions/*.csv; figures/*.png | NOT EXECUTED | E0,E1,E5,E7,E2,E3 |
| EN | M4 | available | NOT available | ENG/train.csv (+ locked test files) | cached embeddings (.npy) + LR heads; metrics/*.json; predictions/*.csv; figures/*.png | NOT EXECUTED | E0,E1,E5,E7,E2,E3,E6 |
| EN | M5 | available | NOT available | ENG/train.csv (+ locked test files) | LoRA adapter per stage + history; metrics/*.json; predictions/*.csv; figures/*.png | NOT EXECUTED | E0,E1,E5,E7,E2,E3,E6 |

## Experiments E0-E7

| exp | KK | RU | EN | needs |
|---|---|---|---|---|
| E0 Shortcut learning | A,B,C (labeled_by exists) | B,C only (no labeled_by) | B,C only | frozen splits |
| E1 Baseline comparison | S1+S2 | S1+S2 (THREAT caveat) | S1 only | M1-M5 finished on frozen splits |
| E2 Zero-shot transfer | as source/target | as source/target | as source/target | all three Stage-1 models; caveat on policy mismatch |
| E3 Joint training | yes | yes | yes (S1) | per-language + overall reporting |
| E4 Human vs Rule | yes (labeled_by) | no metadata | no metadata | valid source groups only |
| E5 Cascade | yes | yes | no (no Stage 2) | thresholds from Validation only |
| E6 Shared encoder + 2 heads | yes | yes | binary head only | 3-class loss on typed rows only |
| E7 Ablations | hypothesis-driven | hypothesis-driven | hypothesis-driven | clear hypothesis each |

Output root: `Toxicity_Detection/{KK,RU,EN}/M1..M5/` and `Toxicity_Detection/experiments/E0..E7/` (never overwrite across languages/models).
