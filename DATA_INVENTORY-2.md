# DATA_INVENTORY

_Generated 2026-11-15 23:43 by `00_PROJECT_INVENTORY.ipynb`. Read-only inspection; no data modified._

## KK_merged — `KZ/kz_toxicity_merged (1).tsv`

- Language: **KK** | Format: TSV | Role: source (intermediate merged file)
- Rows: **12,569** | Columns: 12 | Size: 4.33 MB
- SHA-256: `acc8b9c0b7f0fb14c1ca16248886b6a9b01ec25bf7b671d035bc576d8ea81b64`
- Duplicate IDs (`sample_id`): **0** | Missing IDs: 0
- Empty/blank text: 0
- Exact duplicate texts: 0 extra rows (0 rows in duplicate groups)
- Normalized duplicates (NFKC, lowercase, punctuation stripped): 51 extra rows (85 rows in groups)
- Normalized-duplicate groups with conflicting binary labels: 6
- Text length (chars): mean=116.3, 50%=57.0, max=10935.0
- Near-duplicates: **not computed here** (belongs to the split-preparation notebook).

Columns / missing values:

| column | missing | unique |
|---|---|---|
| sample_id | 0 | 12569 |
| text | 0 | 12569 |
| label | 1934 | 3 |
| severity | 1934 | 2 |
| labeled_by | 1934 | 2 |
| gold_binary_label | 0 | 2 |
| gold_type_label | 7804 | 3 |
| profanity_present | 0 | 2 |
| confidence | 0 | 3 |
| review_required | 0 | 2 |
| annotation_note | 0 | 6948 |
| source_file | 0 | 14 |

Label distributions:

- `label`: insult: 5,388, hate: 3,139, threat: 2,108, <NA>: 1,934
- `severity`: medium: 5,388, high: 5,247, <NA>: 1,934
- `labeled_by`: rule: 5,697, human: 4,938, <NA>: 1,934
- `gold_binary_label`: NON_TOXIC: 7,804, TOXIC: 4,765
- `gold_type_label`: <NA>: 7,804, INSULT: 2,599, HATE: 1,765, THREAT: 401
- `profanity_present`: NO: 8,990, YES: 3,579
- `confidence`: HIGH: 5,213, MEDIUM: 4,866, LOW: 2,490
- `review_required`: NO: 9,288, YES: 3,281

### KK: consistency and quality policy checks

Binary label vs type label:

| gold_binary_label | HATE | INSULT | NONE | THREAT |
|---|---|---|---|---|
| NON_TOXIC | 0 | 0 | 7804 | 0 |
| TOXIC | 1765 | 2599 | 0 | 401 |

- TOXIC without type: **0** | NON_TOXIC with a type: **0**

Stage 2 candidate subsets (rows with a type label):

| rule | total | INSULT | HATE | THREAT |
|---|---|---|---|---|
| all typed rows (raw) | 4765 | 2599 | 1765 | 401 |
| archived notebooks: review_required==NO and confidence!=LOW | 3073 | 1834 | 1123 | 116 |
| master-context Clean: review_required==NO and confidence in {HIGH,MEDIUM} | 3073 | 1834 | 1123 | 116 |

- Rows where `confidence` is missing: 0; `review_required` missing: 0. Both rules give identical subsets on this file, but `!= LOW` would silently count a missing confidence as clean.
- Stage 1 Clean population (master-context definition): 9,037 of 12,569 (TOXIC 3,073)

### KK: source / annotator metadata

- Rows with `label` present: 10,635 of 12,569; with `labeled_by`: 10,635; with `severity`: 10,635

`labeled_by` vs `gold_binary_label`:

| labeled_by | NON_TOXIC | TOXIC |
|---|---|---|
| <NA> | 1147 | 787 |
| human | 2695 | 2243 |
| rule | 3962 | 1735 |

`label` (legacy column) vs `gold_type_label`:

| label | HATE | INSULT | NONE | THREAT |
|---|---|---|---|---|
| <NA> | 289 | 421 | 1147 | 77 |
| hate | 1057 | 385 | 1660 | 37 |
| insult | 310 | 1747 | 3256 | 75 |
| threat | 109 | 46 | 1741 | 212 |

Top `source_file` values:

| source_file | rows |
|---|---|
| train_1_annotated.tsv | 967 |
| train_3_independent_annotations.tsv | 967 |
| train_4_annotated.tsv | 967 |
| train_5_annotated.tsv | 967 |
| train_6_annotated.tsv | 967 |
| train_7_annotated.tsv | 967 |
| train_8_annotated.tsv | 967 |
| train_10_reannotated.tsv | 967 |
| train_11_annotated_with_text.tsv | 967 |
| train_12_reviewed.tsv | 967 |

Note: `labeled_by`, `severity`, `label` are legacy fields that exist only for KK; they must not be used as predictive features (E0-A / E4 are the only intended uses).


## RU_gold — `RU/ru_toxicity_gold_annotation (1).csv`

- Language: **RU** | Format: CSV | Role: source
- Rows: **14,412** | Columns: 8 | Size: 5.82 MB
- SHA-256: `aa6ddadc5bd33a9064b36180ab7b3e7605ea74a0b939b3b2e4212b2526bd80ea`
- Duplicate IDs (`sample_id`): **0** | Missing IDs: 0
- Empty/blank text: 0
- Exact duplicate texts: 0 extra rows (0 rows in duplicate groups)
- Normalized duplicates (NFKC, lowercase, punctuation stripped): 261 extra rows (521 rows in groups)
- Normalized-duplicate groups with conflicting binary labels: 3
- Text length (chars): mean=176.5, 50%=101.0, max=7404.0
- Near-duplicates: **not computed here** (belongs to the split-preparation notebook).

Columns / missing values:

| column | missing | unique |
|---|---|---|
| sample_id | 0 | 14412 |
| comment | 0 | 14412 |
| gold_binary_label | 0 | 2 |
| gold_type_label | 11430 | 3 |
| profanity_present | 0 | 2 |
| confidence | 0 | 3 |
| review_required | 0 | 2 |
| annotation_note | 0 | 4259 |

Label distributions:

- `gold_binary_label`: NON_TOXIC: 11,430, TOXIC: 2,982
- `gold_type_label`: <NA>: 11,430, INSULT: 1,956, HATE: 967, THREAT: 59
- `profanity_present`: NO: 12,571, YES: 1,841
- `confidence`: HIGH: 9,631, MEDIUM: 2,640, LOW: 2,141
- `review_required`: NO: 14,016, YES: 396

### RU: consistency and quality policy checks

Binary label vs type label:

| gold_binary_label | HATE | INSULT | NONE | THREAT |
|---|---|---|---|---|
| NON_TOXIC | 0 | 0 | 11430 | 0 |
| TOXIC | 967 | 1956 | 0 | 59 |

- TOXIC without type: **0** | NON_TOXIC with a type: **0**

Stage 2 candidate subsets (rows with a type label):

| rule | total | INSULT | HATE | THREAT |
|---|---|---|---|---|
| all typed rows (raw) | 2982 | 1956 | 967 | 59 |
| archived notebooks: review_required==NO and confidence!=LOW | 2309 | 1593 | 712 | 4 |
| master-context Clean: review_required==NO and confidence in {HIGH,MEDIUM} | 2309 | 1593 | 712 | 4 |

- Rows where `confidence` is missing: 0; `review_required` missing: 0. Both rules give identical subsets on this file, but `!= LOW` would silently count a missing confidence as clean.
- Stage 1 Clean population (master-context definition): 12,157 of 14,412 (TOXIC 2,309)


## EN_train — `ENG/train.csv`

- Language: **EN** | Format: CSV | Role: source (Jigsaw train)
- Rows: **159,571** | Columns: 8 | Size: 68.8 MB
- SHA-256: `bd4084611bd27c939ba98e5e63bc3e5a2c1a4e99477dcba46c829e4c986c429d`
- Duplicate IDs (`id`): **0** | Missing IDs: 0
- Empty/blank text: 0
- Exact duplicate texts: 0 extra rows (0 rows in duplicate groups)
- Normalized duplicates (NFKC, lowercase, punctuation stripped): 801 extra rows (1,347 rows in groups)
- Normalized-duplicate groups with conflicting binary labels: 25
- Text length (chars): mean=394.1, 50%=205.0, max=5000.0
- Near-duplicates: **not computed here** (belongs to the split-preparation notebook).

Columns / missing values:

| column | missing | unique |
|---|---|---|
| id | 0 | 159571 |
| comment_text | 0 | 159571 |
| toxic | 0 | 2 |
| severe_toxic | 0 | 2 |
| obscene | 0 | 2 |
| threat | 0 | 2 |
| insult | 0 | 2 |
| identity_hate | 0 | 2 |

Label distributions:

- `toxic`: 0: 144,277, 1: 15,294
- `severe_toxic`: 0: 157,976, 1: 1,595
- `obscene`: 0: 151,122, 1: 8,449
- `threat`: 0: 159,093, 1: 478
- `insult`: 0: 151,694, 1: 7,877
- `identity_hate`: 0: 158,166, 1: 1,405

### EN: Jigsaw multi-label analysis

Original positive counts: toxic=15,294, severe_toxic=1,595, obscene=8,449, threat=478, insult=7,877, identity_hate=1,405
- `EN_BINARY_RULE = any_of_six`: TOXIC=16,225, NON_TOXIC=143,346 (10.17% toxic). `toxic` column alone would give 15,294 positives.
- Rows with >=2 positive labels: 9,865 (labels overlap, they are NOT mutually exclusive).
- Rows positive ONLY via `obscene` (profanity, any target): 317; ONLY via `toxic`: 5,666.
- Stage 2 (INSULT/HATE/THREAT, mutually exclusive) is **not derivable** without a validated annotation policy; no mapping was created.
- Cross-language caveat: Jigsaw counts untargeted profanity as TOXIC; KK/RU policy does not. EN metrics are not equivalent to KK/RU metrics.


## EN_test — `ENG/test.csv`

- Language: **EN** | Format: CSV | Role: LOCKED test inputs (final evaluation only)
- Rows: **153,164** | Columns: 2 | Size: 60.35 MB
- SHA-256: `c2513ce4abb98c4d1d216e3ca0d4377d57589a0989aa8c06a840509a16c786e8`
- Duplicate IDs (`id`): **0** | Missing IDs: 0
- Empty/blank text: 1
- Exact duplicate texts: 0 extra rows (0 rows in duplicate groups)
- Normalized duplicates (NFKC, lowercase, punctuation stripped): 1,188 extra rows (1,709 rows in groups)
- Normalized-duplicate groups with conflicting binary labels: n/a
- Text length (chars): mean=364.9, 50%=180.0, max=5000.0
- Near-duplicates: **not computed here** (belongs to the split-preparation notebook).

Columns / missing values:

| column | missing | unique |
|---|---|---|
| id | 0 | 153164 |
| comment_text | 0 | 153164 |

Label distributions:



## EN_test_labels — `ENG/test_labels.csv`

- Language: **EN** | Format: CSV | Role: LOCKED test labels (-1 = not scored)
- Rows: **153,164** | Columns: 7 | Size: 4.98 MB
- SHA-256: `2a56dcbeba5c05f965a636f56cb5ae972bad60c3b952c239b49be18d7ab70f49`
- Duplicate IDs (`id`): **0** | Missing IDs: 0

Columns / missing values:

| column | missing | unique |
|---|---|---|
| id | 0 | 153164 |
| toxic | 0 | 3 |
| severe_toxic | 0 | 3 |
| obscene | 0 | 3 |
| threat | 0 | 3 |
| insult | 0 | 3 |
| identity_hate | 0 | 3 |

Label distributions:

- `toxic`: -1: 89,186, 0: 57,888, 1: 6,090
- `severe_toxic`: -1: 89,186, 0: 63,611, 1: 367
- `obscene`: -1: 89,186, 0: 60,287, 1: 3,691
- `threat`: -1: 89,186, 0: 63,767, 1: 211
- `insult`: -1: 89,186, 0: 60,551, 1: 3,427
- `identity_hate`: -1: 89,186, 0: 63,266, 1: 712

### EN: test_labels analysis

- Rows with all six labels = -1 (not scored): **89,186**; rows with partially -1: 0
- Scored rows: **63,978** -> any_of_six TOXIC: 6,243 (9.76%)
- This is the LOCKED holdout. It must not be used for training, tuning, threshold or epoch selection.


## EN_sample_submission — `ENG/sample_submission.csv`

- Language: **EN** | Format: CSV | Role: Kaggle format template (not data)
- Rows: **153,164** | Columns: 7 | Size: 6.28 MB
- SHA-256: `81dc6e1f9eeb89ebb9e651a9ea6a3c971980ae9d12e29c687adcadfe610813b5`
- Duplicate IDs (`id`): **0** | Missing IDs: 0

Columns / missing values:

| column | missing | unique |
|---|---|---|
| id | 0 | 153164 |
| toxic | 0 | 1 |
| severe_toxic | 0 | 1 |
| obscene | 0 | 1 |
| threat | 0 | 1 |
| insult | 0 | 1 |
| identity_hate | 0 | 1 |

Label distributions:

- `toxic`: 0.5: 153,164
- `severe_toxic`: 0.5: 153,164
- `obscene`: 0.5: 153,164
- `threat`: 0.5: 153,164
- `insult`: 0.5: 153,164
- `identity_hate`: 0.5: 153,164

### EN: sample_submission check

- IDs identical to test.csv: **True**. This file is only a Kaggle template and carries no labels.


## Summary table

| file | lang | rows | cols | role |
|---|---|---|---|---|
| KZ/kz_toxicity_merged (1).tsv | KK | 12,569 | 12 | source (intermediate merged file) |
| RU/ru_toxicity_gold_annotation (1).csv | RU | 14,412 | 8 | source |
| ENG/train.csv | EN | 159,571 | 8 | source (Jigsaw train) |
| ENG/test.csv | EN | 153,164 | 2 | LOCKED test inputs (final evaluation only) |
| ENG/test_labels.csv | EN | 153,164 | 7 | LOCKED test labels (-1 = not scored) |
| ENG/sample_submission.csv | EN | 153,164 | 7 | Kaggle format template (not data) |
