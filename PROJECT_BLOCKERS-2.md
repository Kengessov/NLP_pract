# PROJECT_BLOCKERS

_Generated 2026-11-15 23:43. Blockers are listed, **not** auto-resolved: no data was modified and no split was created._

| # | Blocker | Severity | Needed decision / artifact |
|---|---|---|---|
| B1 | Shared split manifests missing | CRITICAL | `Toxicity_Detection/splits/{LANG}_stage{1,2}_{train,val,test}_ids.csv` + `data_card.json` (approved, frozen) |
| B2 | KK: archive holds the intermediate 12,569-row file, not the approved package (Train 14,502 / Val 1,817 / Test 1,824) | CRITICAL | Approved KK Train/Val/Test files + manifests; locked KK Test must not be replaced |
| B3 | Legacy KK results were produced on a self-made split (10,055 / 1,257 / 1,257) | HIGH | Treat stored KK M1/M2/M4 outputs as historical; re-run on approved split |
| B4 | Test split evaluated inside every model notebook (and unguarded official Jigsaw test cell in EN) | HIGH | Authorization + redesign: test only in final evaluation notebook |
| B5 | EN Stage 2 not available (Jigsaw labels overlap; no validated mapping) | MEDIUM | Validated annotation policy, or keep EN Stage 1 only (E5/E6 EN heads skipped) |
| B6 | RU Stage 2 THREAT: raw 59, archived-filter 4, master-Clean 4 | HIGH | Decision: report-only limitation / merge policy; never synthetic labels |
| B7 | KK annotation uncertainty: review_required=YES 3,281, confidence=LOW 2,490; 'labeled_by' rule-based 5,697 | MEDIUM | Freeze per-language Full/Clean policy (option C) explicitly |
| B8 | Quality rule mismatch: notebooks use `confidence != LOW` (missing counts as clean); master definition = HIGH/MEDIUM | MEDIUM | Align code to the frozen Clean definition |
| B9 | Hard-coded `C:\Users\n_kengessov\Documents\NLP` in all 15 notebooks; KK file name hard-coded with ` (1)` | MEDIUM | Configurable ROOT (env var / cell) in all future notebooks |
| B10 | Inconsistent execution environments across stored outputs: KK/M1: py 3.13.9; KK/M2: py 3.13.9; KK/M4: py 3.11.0rc2 | MEDIUM | One frozen conda env per computer (see SETUP in the chat answer); torch CUDA build for RTX 5060 |
| B11 | M4 KK stored run: CPU-only torch, errors (`pd`/`df` not defined) -> M4 has never completed on GPU | MEDIUM | Re-run after environment fix |
| B12 | EN M4/M5 have CPU caps (20,000/4,000/4,000) when no GPU is found | MEDIUM | Run on GPU, never silently capped |
| B13 | Missing in every notebook: bootstrap CI, data/split hashes in run metadata, timing, OOM recovery | MEDIUM | Add in v2 notebooks |
| B14 | EN vs KK/RU annotation-policy difference (untargeted profanity) | INFO | Always caveat cross-language comparisons (E2/E3) |

## Facts behind the table

- KK raw type counts: {'INSULT': 2599, 'HATE': 1765, 'THREAT': 401}; archived strict filter: 3073 rows {'INSULT': 1834, 'HATE': 1123, 'THREAT': 116}; master Clean: 3073 rows {'INSULT': 1834, 'HATE': 1123, 'THREAT': 116}
- RU raw type counts: {'INSULT': 1956, 'HATE': 967, 'THREAT': 59}; archived strict filter: 2309 rows {'INSULT': 1593, 'HATE': 712, 'THREAT': 4}; master Clean: 2309 rows {'INSULT': 1593, 'HATE': 712, 'THREAT': 4}
- Notebooks with stored (historical) metrics: KK/M1, KK/M2
- Splits directory present in archive: **False**
