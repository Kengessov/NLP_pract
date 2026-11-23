# KK — improved notebooks (nlp-engineering review)

Originals are untouched. New files:

| File | What |
|---|---|
| `../toxkit.py` | shared code: preprocessing, strict splits, dataset fingerprint, metrics, threshold/bias tuning, bootstrap CI |
| `../compare_models.py` | `python compare_models.py KK` — table of M1–M5 + warning if models saw different data |
| `00_SPLITS_KK.ipynb` | rebuild KK splits ONCE for the current TSV (old ones are backed up) |
| `M*/…_KK_improved.ipynb` | M1–M5 rewritten on top of `toxkit` |

## Run order

1. `00_SPLITS_KK.ipynb` — the current `kz_toxicity_merged.tsv` (12 589 rows) no longer matches the saved splits
   (20 stage-1 rows unused, 122 stage-2 ids missing). Copy the printed fingerprint.
2. Paste it into `EXPECTED_FINGERPRINT` in each `*_improved` notebook (optional, but protects from silent data swaps).
3. Smoke test: set env `FAST_DEV_RUN=1`, run all five; then unset and run for real.
4. `python compare_models.py KK` from `Toxicity_Detection/` — must print `OK: all models evaluated on identical rows.`

M4 now needs `sentence-transformers` (the first cell installs it). Default encoder
`intfloat/multilingual-e5-base`; set `ENCODER = "xlm-roberta-base"` to reproduce the old baseline.
