"""toxkit - shared code for the Toxicity_Detection M1-M5 notebooks.

One module instead of five copy-pasted blocks, so every model uses the SAME
preprocessing, splits, metrics and checks (nlp-engineering: "apply identical
preprocessing everywhere - share one function").

Usage inside a notebook that lives in Toxicity_Detection/<LANG>/<MODEL>/:

    import sys
    from pathlib import Path
    sys.path.insert(0, str(next(p for p in [Path.cwd(), *Path.cwd().parents]
                                if (p / "toxkit.py").exists())))
    import toxkit as tk
    run = tk.Run(lang="KK", model_id="M1", model_dir_name="M1_LogisticRegression")

Main pieces
-----------
normalize_text()          single, versioned text cleaning (Kazakh/Russian aware)
Run                       paths, seed, data fingerprint, evaluation, summary
load_kk()                 KK data + stage-2 strict filter + fingerprint
build_parts()             STRICT split loading: fails if split ids and data disagree
tune_threshold()          binary decision threshold picked on val (macro-F1)
tune_class_bias()         per-class additive bias for multiclass, picked on val
bootstrap_ci()            95% CI for macro-F1 (small test sets, e.g. 17 THREAT rows)
"""
from __future__ import annotations

import hashlib
import html
import json
import os
import random
import re
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

import numpy as np
import pandas as pd

__version__ = "1.2.0"

STAGE1_LABELS = ["NON_TOXIC", "TOXIC"]        # 0 / 1
STAGE2_LABELS = ["INSULT", "HATE", "THREAT"]  # 0 / 1 / 2
ID_COL, TEXT_COL = "sample_id", "text"

# --------------------------------------------------------------------------
# 1. Preprocessing - ONE function, versioned, saved next to every model
# --------------------------------------------------------------------------
PREPROC_VERSION = "kkru-v1"

_TAG = re.compile(r"<[^>]{1,200}>")
_URL = re.compile(r"(?:https?://|www\.)\S+", re.IGNORECASE)
_EMAIL = re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.-]+\b")
_MENTION = re.compile(r"(?<!\w)@\w+")
_ZERO_WIDTH = re.compile("[​‌‍⁠﻿­]")
_REPEAT_CHAR = re.compile(r"(\w)\1{2,}")          # "жамааан" -> "жамаан"
_REPEAT_PUNCT = re.compile(r"([!?.,)(])\1{2,}")    # "!!!!!" -> "!!"
_PUNCT = re.compile(r"[^\w\s<>\U0001F000-\U0001FAFF☀-➿]")   # keeps emoji
_SPACES = re.compile(r"\s+")
_CYR = re.compile(r"[Ѐ-ӿ]")
_LAT = re.compile(r"[A-Za-z]")
_WORD = re.compile(r"\w+")

# Latin letters that look identical to Cyrillic ones. Mixed-script words
# ("кoтaқ" with Latin o/a) are a classic toxicity-filter evasion; only words
# that already contain Cyrillic are converted, pure Latin words stay intact.
_HOMOGLYPHS = str.maketrans({
    "a": "а", "e": "е", "o": "о", "p": "р", "c": "с", "x": "х", "y": "у",
    "k": "к", "m": "м", "t": "т", "b": "в", "h": "н",
    "A": "А", "E": "Е", "O": "О", "P": "Р", "C": "С", "X": "Х", "Y": "У",
    "K": "К", "M": "М", "T": "Т", "B": "В", "H": "Н",
})


def _fix_mixed_script(word: str) -> str:
    if _CYR.search(word) and _LAT.search(word):
        return word.translate(_HOMOGLYPHS)
    return word


@dataclass(frozen=True)
class PreprocConfig:
    """Saved with each model so training and inference clean text identically."""
    lowercase: bool = True        # True for TF-IDF / fastText; False for cased XLM-R
    strip_punct: bool = False     # True only for fastText-style tokenisation
    url_token: str = "<url>"
    user_token: str = "<user>"
    fix_homoglyphs: bool = True
    squeeze_repeats: bool = True
    version: str = PREPROC_VERSION

    def to_dict(self) -> dict:
        return dict(self.__dict__)


TFIDF_CFG = PreprocConfig(lowercase=True)
FASTTEXT_CFG = PreprocConfig(lowercase=True, strip_punct=True)
TRANSFORMER_CFG = PreprocConfig(lowercase=False)


def normalize_text(text, cfg: PreprocConfig = TFIDF_CFG) -> str:
    """decode -> strip markup -> NFC -> placeholders -> homoglyphs -> case -> noise -> spaces.

    Emoji are kept on purpose: they carry toxicity signal.
    """
    if text is None or (isinstance(text, float) and text != text):   # None / NaN
        return ""
    t = html.unescape(str(text))
    t = _TAG.sub(" ", t)
    t = unicodedata.normalize("NFC", t)
    t = _ZERO_WIDTH.sub("", t)
    t = _URL.sub(f" {cfg.url_token} ", t)
    t = _EMAIL.sub(f" {cfg.user_token} ", t)
    t = _MENTION.sub(f" {cfg.user_token} ", t)
    if cfg.fix_homoglyphs:
        t = _WORD.sub(lambda m: _fix_mixed_script(m.group(0)), t)
    if cfg.lowercase:
        t = t.lower()
    if cfg.squeeze_repeats:
        t = _REPEAT_CHAR.sub(r"\1\1", t)
        t = _REPEAT_PUNCT.sub(r"\1\1", t)
    if cfg.strip_punct:
        t = _PUNCT.sub(" ", t)
    return _SPACES.sub(" ", t).strip()


def normalize_many(texts, cfg: PreprocConfig = TFIDF_CFG) -> list[str]:
    return [normalize_text(t, cfg) for t in texts]


def script_stats(texts) -> dict:
    """Share of texts that are Cyrillic / Latin / mixed - tells whether
    Kazakh Latin-script (2021 alphabet) or translit needs special handling."""
    c = dict(cyrillic=0, latin=0, mixed=0, other=0)
    for t in texts:
        t = str(t)
        cy, la = bool(_CYR.search(t)), bool(_LAT.search(t))
        c["mixed" if cy and la else "cyrillic" if cy else "latin" if la else "other"] += 1
    n = max(sum(c.values()), 1)
    return {k: round(v / n, 4) for k, v in c.items()}


# --------------------------------------------------------------------------
# 2. Paths, environment, packages
# --------------------------------------------------------------------------
def detect_data_root(override: str | None = None) -> Path:
    """<DATA_ROOT>/{ENG,KZ,RU} and <DATA_ROOT>/Toxicity_Detection/..."""
    override = override or os.environ.get("TOX_DATA_ROOT")
    if override:
        return Path(override)
    here = Path.cwd().resolve()
    for p in [here, *here.parents]:
        if (p / "Toxicity_Detection").is_dir() and any((p / d).is_dir() for d in ("ENG", "KZ", "RU")):
            return p
    for p in [here, *here.parents]:
        if p.name == "Toxicity_Detection":
            return p.parent
    raise FileNotFoundError("DATA_ROOT not found: set the TOX_DATA_ROOT environment variable.")


def find_file(data_root: Path, folder: str, pattern: str) -> Path:
    d = data_root / folder
    hits = sorted(d.glob(pattern)) if d.is_dir() else []
    if not hits:
        raise FileNotFoundError(f"No file matching {pattern!r} in {d}")
    if len(hits) > 1:
        raise RuntimeError(f"Several files match {pattern!r} in {d}: {[h.name for h in hits]}. "
                           f"Keep exactly one, or pass the exact file name.")
    return hits[0]


def seed_everything(seed: int = 42) -> None:
    random.seed(seed)
    np.random.seed(seed)
    try:
        import torch
        torch.manual_seed(seed)
        if torch.cuda.is_available():
            torch.cuda.manual_seed_all(seed)
    except ImportError:
        pass


def save_json(obj, path) -> None:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(obj, ensure_ascii=False, indent=2, default=str), encoding="utf-8")


def file_sha256(path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def label_fingerprint(df: pd.DataFrame, label_cols) -> str:
    """Hash of (id, labels) - changes whenever any label or row changes,
    independent of file encoding / column order."""
    cols = [ID_COL, *label_cols]

    def cell(v):
        # explicit: pandas 2 turns NaN into "nan" with astype(str), pandas 3 keeps it
        # missing -> different hash for the same file. Never rely on astype/to_csv here.
        return "" if pd.isna(v) else str(v).strip()

    rows = sorted("\x1f".join(cell(v) for v in r) for r in df[cols].itertuples(index=False, name=None))
    return hashlib.sha256("\n".join(rows).encode("utf-8")).hexdigest()[:16]


# --------------------------------------------------------------------------
# 3. Data
# --------------------------------------------------------------------------
def load_kk(data_root: Path, file_pattern: str = "kz_toxicity_merged*.tsv",
            expected_fingerprint: str | None = None):
    """Returns (df_stage1, df_stage2, info). Stage 2 = strict quality filter."""
    path = find_file(data_root, "KZ", file_pattern)
    df = pd.read_csv(path, sep="\t", encoding="utf-8-sig")
    df[ID_COL] = df[ID_COL].astype(str)
    if df[ID_COL].duplicated().any():
        dup = df.loc[df[ID_COL].duplicated(), ID_COL].head(5).tolist()
        raise ValueError(f"Duplicate sample_id in {path.name}: {dup}")
    df["y"] = (df["gold_binary_label"] == "TOXIC").astype(int)

    bad = df[(df["y"] == 1) != df["gold_type_label"].isin(STAGE2_LABELS)]
    if len(bad):
        print(f"WARNING: {len(bad)} rows where TOXIC <=> type label is inconsistent")

    type_to_id = {lab: i for i, lab in enumerate(STAGE2_LABELS)}
    df2 = df[df["gold_type_label"].isin(STAGE2_LABELS)
             & (df["review_required"] == "NO") & (df["confidence"] != "LOW")].copy()
    df2["y"] = df2["gold_type_label"].map(type_to_id).astype(int)

    fp = label_fingerprint(df, ["gold_binary_label", "gold_type_label", "review_required", "confidence"])
    info = dict(file=path.name, file_sha256=file_sha256(path)[:16], label_fingerprint=fp,
                n_stage1=len(df), n_stage2=len(df2),
                stage1_counts=df["gold_binary_label"].value_counts().to_dict(),
                stage2_counts=df2["gold_type_label"].value_counts().to_dict(),
                scripts=script_stats(df[TEXT_COL]))
    print(json.dumps(info, ensure_ascii=False, indent=1))
    if expected_fingerprint and fp != expected_fingerprint:
        raise RuntimeError(f"Dataset changed: fingerprint {fp} != expected {expected_fingerprint}. "
                           f"Rebuild splits (make_splits) and re-run ALL models M1-M5.")
    return df, df2, info


def _strict_stage2(df):
    type_to_id = {lab: i for i, lab in enumerate(STAGE2_LABELS)}
    df2 = df[df["gold_type_label"].isin(STAGE2_LABELS)
             & (df["review_required"] == "NO") & (df["confidence"] != "LOW")].copy()
    df2["y"] = df2["gold_type_label"].map(type_to_id).astype(int)
    return df2


def load_ru(data_root: Path, file_pattern: str = "ru_toxicity_gold_annotation*.csv"):
    """RU gold annotations (text column 'comment'). Returns (df_stage1, df_stage2, info)."""
    path = find_file(data_root, "RU", file_pattern)
    df = pd.read_csv(path, encoding="utf-8-sig").rename(columns={"comment": TEXT_COL})
    df[ID_COL] = df[ID_COL].astype(str)
    if df[ID_COL].duplicated().any():
        raise ValueError(f"Duplicate sample_id in {path.name}")
    df["y"] = (df["gold_binary_label"] == "TOXIC").astype(int)
    df2 = _strict_stage2(df)
    info = dict(file=path.name, file_sha256=file_sha256(path)[:16],
                label_fingerprint=label_fingerprint(df, ["gold_binary_label", "gold_type_label",
                                                         "review_required", "confidence"]),
                n_stage1=len(df), n_stage2=len(df2),
                stage1_counts=df["gold_binary_label"].value_counts().to_dict(),
                stage2_counts=df2["gold_type_label"].value_counts().to_dict(),
                scripts=script_stats(df[TEXT_COL]))
    print(json.dumps(info, ensure_ascii=False, indent=1))
    return df, df2, info


JIGSAW_SIX = ["toxic", "severe_toxic", "obscene", "threat", "insult", "identity_hate"]


def load_en(data_root: Path):
    """Jigsaw ENG/train.csv, binary target = any of the six labels. Returns (df, info)."""
    path = find_file(data_root, "ENG", "train.csv")
    df = pd.read_csv(path).rename(columns={"id": ID_COL, "comment_text": TEXT_COL})
    df[ID_COL] = df[ID_COL].astype(str)
    df["y"] = (df[JIGSAW_SIX].sum(axis=1) > 0).astype(int)
    info = dict(file=path.name, file_sha256=file_sha256(path)[:16],
                label_fingerprint=label_fingerprint(df, JIGSAW_SIX), n_stage1=len(df),
                stage1_counts={"TOXIC": int(df["y"].sum()), "NON_TOXIC": int((1 - df["y"]).sum())})
    print(json.dumps(info, ensure_ascii=False, indent=1))
    return df, info


def load_en_official(data_root: Path) -> pd.DataFrame:
    """Official Jigsaw test rows with released labels (test_labels != -1)."""
    tst = pd.read_csv(find_file(data_root, "ENG", "test.csv"))
    lab = pd.read_csv(find_file(data_root, "ENG", "test_labels.csv"))
    m = tst.merge(lab, on="id")
    m = m[(m[JIGSAW_SIX] != -1).all(axis=1)].copy()
    m = m.rename(columns={"id": ID_COL, "comment_text": TEXT_COL})
    m[ID_COL] = m[ID_COL].astype(str)
    m["y"] = (m[JIGSAW_SIX].sum(axis=1) > 0).astype(int)
    print(f"official Jigsaw test with labels: {len(m)} rows, TOXIC {m['y'].mean():.1%}")
    return m.reset_index(drop=True)


# --------------------------------------------------------------------------
# 4. Splits - created once, checked strictly on every load
# --------------------------------------------------------------------------
def _split_paths(splits_dir: Path, lang: str, stage: str) -> dict:
    return {s: splits_dir / f"{lang}_{stage}_{s}_ids.csv" for s in ("train", "val", "test")}


def _write_splits(splits_dir, lang, stage, fingerprint, seed, assignment: dict, overwrite, extra=None):
    paths = _split_paths(splits_dir, lang, stage)
    if any(p.exists() for p in paths.values()) and not overwrite:
        raise FileExistsError(f"{lang}_{stage} splits exist; pass overwrite=True to rebuild "
                              f"(then re-run every model - old metrics become incomparable).")
    splits_dir.mkdir(parents=True, exist_ok=True)
    for name, ids in assignment.items():
        pd.DataFrame({ID_COL: list(ids)}).to_csv(paths[name], index=False)
    save_json(dict(lang=lang, stage=stage, fingerprint=fingerprint, seed=seed,
                   sizes={k: len(v) for k, v in assignment.items()}, **(extra or {})),
              splits_dir / f"{lang}_{stage}_manifest.json")
    print(f"[splits] {lang}_{stage} written: " + " ".join(f"{k}={len(v)}" for k, v in assignment.items()))


def make_splits(df: pd.DataFrame, splits_dir: Path, lang: str, stage: str, fingerprint: str,
                strat=None, seed: int = 42, overwrite: bool = False) -> None:
    """Stratified 70/15/15 + manifest with the dataset fingerprint.
    strat: labels to stratify on (default df['y']). For KK stage 1 pass the
    4-way label NON_TOXIC/INSULT/HATE/THREAT so the derived stage-2 splits
    keep the rare THREAT class balanced too."""
    from sklearn.model_selection import train_test_split
    ids = df[ID_COL].values
    s = np.asarray(df["y"].values if strat is None else strat)
    tr, tmp, _, s_tmp = train_test_split(ids, s, test_size=0.30, stratify=s, random_state=seed)
    va, te = train_test_split(tmp, test_size=0.50, stratify=s_tmp, random_state=seed)
    _write_splits(splits_dir, lang, stage, fingerprint, seed, dict(train=tr, val=va, test=te), overwrite)


def derive_splits(df_sub: pd.DataFrame, splits_dir: Path, lang: str, from_stage: str, to_stage: str,
                  fingerprint: str, seed: int = 42, overwrite: bool = False) -> None:
    """Stage-2 split = stage-1 split restricted to stage-2 rows. A stage-2 test
    text is then never in stage-1 train, so the two-stage pipeline can be
    evaluated end-to-end without leakage."""
    keep = set(df_sub[ID_COL].astype(str))
    assignment = {}
    for split, p in _split_paths(splits_dir, lang, from_stage).items():
        ids = pd.read_csv(p, dtype=str).iloc[:, 0]
        assignment[split] = [i for i in ids if i in keep]
    _write_splits(splits_dir, lang, to_stage, fingerprint, seed, assignment, overwrite,
                  extra=dict(derived_from=from_stage))


def splits_match(df: pd.DataFrame, splits_dir: Path, lang: str, stage: str) -> bool:
    """True if the saved split ids are exactly the ids of df (no missing, no extra)."""
    paths = _split_paths(splits_dir, lang, stage)
    if not all(p.exists() for p in paths.values()):
        return False
    ids = [i for p in paths.values() for i in pd.read_csv(p, dtype=str).iloc[:, 0]]
    return len(ids) == len(set(ids)) and set(ids) == set(df[ID_COL].astype(str))


def restamp_manifest(splits_dir: Path, lang: str, stage: str, fingerprint: str, **extra) -> None:
    """Keep the split ids, only record the (new) dataset fingerprint in the manifest."""
    p = splits_dir / f"{lang}_{stage}_manifest.json"
    m = json.loads(p.read_text(encoding="utf-8")) if p.exists() else dict(lang=lang, stage=stage)
    old = m.get("fingerprint")
    m.update(fingerprint=fingerprint, previous_fingerprint=old, **extra)
    save_json(m, p)
    print(f"[splits] {lang}_{stage}: ids unchanged, manifest fingerprint {old} -> {fingerprint}")


def build_parts(df: pd.DataFrame, splits_dir: Path, lang: str, stage: str,
                fingerprint: str | None = None, strict: bool = True,
                fast_dev_run: bool = False, seed: int = 42) -> dict:
    """Load frozen split ids. strict=True raises when ids and data disagree
    (the old code only printed a warning and silently trained on fewer rows)."""
    paths = _split_paths(splits_dir, lang, stage)
    if not all(p.exists() for p in paths.values()):
        raise FileNotFoundError(f"Split ids for {lang}_{stage} missing in {splits_dir}: run make_splits() once.")
    manifest = splits_dir / f"{lang}_{stage}_manifest.json"
    if fingerprint and manifest.exists():
        mf = json.loads(manifest.read_text(encoding="utf-8")).get("fingerprint")
        if mf != fingerprint:
            msg = f"[splits] {lang}_{stage} were built for dataset {mf}, data is now {fingerprint}"
            if strict:
                raise RuntimeError(msg + " -> make_splits(..., overwrite=True) and re-run all models.")
            print("WARNING", msg)
    elif fingerprint:
        print(f"[splits] note: no manifest for {lang}_{stage} (legacy splits) - id check only")

    idx = df.set_index(ID_COL)
    parts, seen = {}, set()
    problems = []
    for split, p in paths.items():
        ids = pd.read_csv(p, dtype=str).iloc[:, 0].tolist()
        seen.update(ids)
        missing = [i for i in ids if i not in idx.index]
        if missing:
            problems.append(f"{split}: {len(missing)} split ids not in data (e.g. {missing[:5]})")
        parts[split] = idx.loc[[i for i in ids if i in idx.index]].reset_index()
    unassigned = sorted(set(idx.index) - seen)
    if unassigned:
        problems.append(f"{len(unassigned)} data rows in no split (e.g. {unassigned[:5]})")
    if problems:
        msg = f"[splits] {lang}_{stage} do not match the data:\n  " + "\n  ".join(problems)
        if strict:
            raise RuntimeError(msg + "\n-> the dataset changed after the splits were made. "
                                     "Rebuild splits and re-run ALL models, or pass strict=False knowingly.")
        print("WARNING", msg)

    if fast_dev_run:
        parts = {s: cap_part(p, c, seed) for (s, p), c in zip(parts.items(), (200, 100, 100))}
    for s, p in parts.items():
        print(f"  {stage}/{s:5s} n={len(p):6d} | " +
              " ".join(f"{k}={v}" for k, v in sorted(p['y'].value_counts().to_dict().items())))
    return parts


def cap_part(part: pd.DataFrame, cap: int | None, seed: int = 42) -> pd.DataFrame:
    """Stratified cap that always keeps >= 1 row of every class."""
    if cap is None or len(part) <= cap:
        return part
    from sklearn.model_selection import train_test_split
    try:
        keep, _ = train_test_split(part.index.to_list(), train_size=cap, stratify=part["y"], random_state=seed)
    except ValueError:
        keep, _ = train_test_split(part.index.to_list(), train_size=cap, random_state=seed)
    keep = set(keep)
    for cls in part["y"].unique():
        if not (part.loc[list(keep), "y"] == cls).any():
            keep.add(part.index[part["y"] == cls][0])
    return part.loc[sorted(keep)].reset_index(drop=True)


# --------------------------------------------------------------------------
# 5. Decision rules tuned on VALIDATION, applied unchanged to TEST
# --------------------------------------------------------------------------
def _macro_f1(y, p, k):
    from sklearn.metrics import f1_score
    return f1_score(y, p, average="macro", labels=list(range(k)), zero_division=0)


macro_f1 = _macro_f1


def tune_threshold(y_val, score_val, n_grid: int = 201) -> float:
    """Binary: threshold on the positive-class score that maximises val macro-F1."""
    y_val, s = np.asarray(y_val).astype(int), np.asarray(score_val, dtype=float)
    grid = np.unique(np.quantile(s, np.linspace(0.01, 0.99, n_grid)))
    f1s = [_macro_f1(y_val, (s >= t).astype(int), 2) for t in grid]
    return float(grid[int(np.argmax(f1s))])


def tune_class_bias(y_val, score_val, grid=np.linspace(-3, 3, 61), n_rounds: int = 3) -> np.ndarray:
    """Multiclass: additive per-class bias b so that argmax(score + b) maximises
    val macro-F1 (coordinate ascent). Pass logits / log-probs / decision values.
    Helps the rare THREAT class without retraining."""
    y_val = np.asarray(y_val).astype(int)
    s = np.asarray(score_val, dtype=float)
    k = s.shape[1]
    b = np.zeros(k)
    best = _macro_f1(y_val, s.argmax(1), k)
    for _ in range(n_rounds):
        for j in range(1, k):                       # class 0 stays the reference
            for g in grid:
                cand = b.copy(); cand[j] = g
                f = _macro_f1(y_val, (s + cand).argmax(1), k)
                if f > best + 1e-9:
                    best, b = f, cand
    return b


def bootstrap_ci(y_true, y_pred, k: int, n_boot: int = 1000, seed: int = 42, alpha: float = 0.05):
    """Percentile CI for macro-F1. With 17 THREAT test rows a single number is noisy."""
    rng = np.random.default_rng(seed)
    y_true, y_pred = np.asarray(y_true), np.asarray(y_pred)
    n = len(y_true)
    vals = [_macro_f1(y_true[i], y_pred[i], k) for i in (rng.integers(0, n, n) for _ in range(n_boot))]
    return float(np.quantile(vals, alpha / 2)), float(np.quantile(vals, 1 - alpha / 2))


def paired_bootstrap(y_true, pred_a, pred_b, k: int, n_boot: int = 2000, seed: int = 42):
    """macro-F1(a) - macro-F1(b) on the same rows: (mean, ci_low, ci_high).
    If the CI excludes 0, a is really better/worse than b on this test set."""
    rng = np.random.default_rng(seed)
    y, a, b = map(np.asarray, (y_true, pred_a, pred_b))
    n = len(y)
    d = []
    for _ in range(n_boot):
        i = rng.integers(0, n, n)
        d.append(_macro_f1(y[i], a[i], k) - _macro_f1(y[i], b[i], k))
    return float(np.mean(d)), float(np.quantile(d, 0.025)), float(np.quantile(d, 0.975))


# --------------------------------------------------------------------------
# 6. Run: one object per notebook run - evaluation + artifacts
# --------------------------------------------------------------------------
@dataclass
class Run:
    lang: str
    model_id: str
    model_dir_name: str
    seed: int = 42
    data_root: Path | None = None
    fast_dev_run: bool = field(default_factory=lambda: os.environ.get("FAST_DEV_RUN", "0") == "1")
    records: list = field(default_factory=list)
    data_info: dict = field(default_factory=dict)

    def __post_init__(self):
        self.data_root = Path(self.data_root) if self.data_root else detect_data_root()
        self.proj = self.data_root / "Toxicity_Detection"
        self.splits_dir = self.proj / "splits"
        self.model_dir = self.proj / self.lang / self.model_dir_name
        if self.model_dir_name:           # "" for utility notebooks (e.g. 00_SPLITS)
            for sub in ("models", "metrics", "predictions", "figures"):
                (self.model_dir / sub).mkdir(parents=True, exist_ok=True)
        seed_everything(self.seed)
        print(f"{self.lang} | {self.model_id} | seed={self.seed} | FAST_DEV_RUN={self.fast_dev_run}"
              f" | toxkit {__version__} | preproc {PREPROC_VERSION}\nmodel dir: {self.model_dir}")

    # ---- evaluation (same metric block as before + data/decision metadata) ----
    def evaluate(self, y_true, y_pred, y_score, labels, stage, split, decision=None):
        import matplotlib.pyplot as plt
        from sklearn.metrics import (accuracy_score, average_precision_score, balanced_accuracy_score,
                                     classification_report, confusion_matrix, f1_score,
                                     precision_recall_curve, precision_score, recall_score, roc_auc_score)
        y_true = np.asarray(y_true).astype(int)
        y_pred = np.asarray(y_pred).astype(int)
        y_score = np.asarray(y_score, dtype=float)
        k, idx = len(labels), list(range(len(labels)))

        def col(i):
            return (y_score if i == 1 else -y_score) if y_score.ndim == 1 else y_score[:, i]

        res = dict(lang=self.lang, model=self.model_id, stage=stage, split=split, n=int(len(y_true)),
                   labels=list(labels), data=self.data_info, preproc_version=PREPROC_VERSION,
                   decision=decision, fast_dev_run=self.fast_dev_run,
                   accuracy=float(accuracy_score(y_true, y_pred)),
                   balanced_accuracy=float(balanced_accuracy_score(y_true, y_pred)),
                   macro_f1=float(f1_score(y_true, y_pred, average="macro", labels=idx, zero_division=0)),
                   weighted_f1=float(f1_score(y_true, y_pred, average="weighted", labels=idx, zero_division=0)))
        lo, hi = bootstrap_ci(y_true, y_pred, k, seed=self.seed)
        res["macro_f1_ci95"] = [lo, hi]
        per, prs, rocs = {}, [], []
        for i, name in enumerate(labels):
            yt, yp = (y_true == i).astype(int), (y_pred == i).astype(int)
            item = dict(precision=float(precision_score(yt, yp, zero_division=0)),
                        recall=float(recall_score(yt, yp, zero_division=0)),
                        f1=float(f1_score(yt, yp, zero_division=0)), support=int(yt.sum()),
                        pr_auc=None, roc_auc=None)
            if 0 < yt.sum() < len(yt):
                item["pr_auc"] = float(average_precision_score(yt, col(i)))
                item["roc_auc"] = float(roc_auc_score(yt, col(i)))
                prs.append(item["pr_auc"]); rocs.append(item["roc_auc"])
            per[name] = item
        res["per_class"] = per
        res["macro_pr_auc"] = float(np.mean(prs)) if prs else None
        res["macro_roc_auc"] = float(np.mean(rocs)) if rocs else None
        res["confusion_matrix"] = confusion_matrix(y_true, y_pred, labels=idx).tolist()

        tag = f"{stage}_{split}"
        md = self.model_dir
        save_json(res, md / "metrics" / f"{tag}_metrics.json")
        dfp = pd.DataFrame({"y_true": y_true, "y_pred": y_pred})
        if y_score.ndim == 1:
            dfp["y_score"] = y_score
        else:
            for i, name in enumerate(labels):
                dfp[f"score_{name}"] = y_score[:, i]
        dfp.to_csv(md / "predictions" / f"{tag}_preds.csv", index=False, encoding="utf-8-sig")

        cm = np.array(res["confusion_matrix"])
        fig, ax = plt.subplots(figsize=(4.5, 4))
        im = ax.imshow(cm, cmap="Blues")
        ax.set_xticks(range(k)); ax.set_xticklabels(labels, rotation=30, ha="right")
        ax.set_yticks(range(k)); ax.set_yticklabels(labels)
        for r in range(k):
            for c in range(k):
                ax.text(c, r, str(cm[r, c]), ha="center", va="center",
                        color="white" if cm[r, c] > cm.max() / 2 else "black")
        ax.set_xlabel("Predicted"); ax.set_ylabel("True"); ax.set_title(f"{self.model_id} {self.lang} {tag}")
        fig.colorbar(im); fig.tight_layout()
        fig.savefig(md / "figures" / f"{tag}_confusion.png", dpi=150); plt.close(fig)

        fig, ax = plt.subplots(figsize=(4.5, 4))
        for i, name in enumerate(labels):
            if per[name]["pr_auc"] is not None:
                pr, rc, _ = precision_recall_curve((y_true == i).astype(int), col(i))
                ax.plot(rc, pr, label=f"{name} (AP={per[name]['pr_auc']:.3f})")
        ax.set_xlabel("Recall"); ax.set_ylabel("Precision"); ax.set_title(f"PR curves: {tag}")
        ax.legend(); fig.tight_layout()
        fig.savefig(md / "figures" / f"{tag}_pr_curve.png", dpi=150); plt.close(fig)

        rpt = classification_report(y_true, y_pred, labels=idx, target_names=list(labels), zero_division=0)
        (md / "metrics" / f"{tag}_report.txt").write_text(rpt, encoding="utf-8")
        self.records.append(res)
        mpa = "-" if res["macro_pr_auc"] is None else f"{res['macro_pr_auc']:.4f}"
        print(f"[{tag}] n={res['n']} | macro_f1={res['macro_f1']:.4f} (95% CI {lo:.3f}-{hi:.3f}) "
              f"| macro_pr_auc={mpa} | bal_acc={res['balanced_accuracy']:.4f}")
        print(rpt)
        return res

    def evaluate_binary(self, stage, y_val, s_val, y_test, s_test, labels=STAGE1_LABELS):
        """Pick threshold on val, report val AND test with that same threshold."""
        thr = tune_threshold(y_val, s_val)
        print(f"{stage}: threshold tuned on val = {thr:.4f}")
        for split, y, s in (("val", y_val, s_val), ("test", y_test, s_test)):
            self.evaluate(y, (np.asarray(s) >= thr).astype(int), s, labels, stage, split,
                          decision=dict(type="threshold", value=thr, tuned_on="val"))
        return thr

    def evaluate_multiclass(self, stage, y_val, s_val, y_test, s_test, labels=STAGE2_LABELS):
        """Pick per-class bias on val, report val AND test with that same bias."""
        b = tune_class_bias(y_val, s_val)
        print(f"{stage}: class bias tuned on val = {np.round(b, 3).tolist()}")
        for split, y, s in (("val", y_val, s_val), ("test", y_test, s_test)):
            s = np.asarray(s, dtype=float)
            self.evaluate(y, (s + b).argmax(1), s, labels, stage, split,
                          decision=dict(type="class_bias", value=b.tolist(), tuned_on="val"))
        return b

    def save_summary(self):
        if not self.records:
            return None
        save_json(self.records, self.model_dir / "metrics" / "summary.json")
        rows = [dict(stage=r["stage"], split=r["split"], n=r["n"], macro_f1=round(r["macro_f1"], 4),
                     ci95=f"{r['macro_f1_ci95'][0]:.3f}-{r['macro_f1_ci95'][1]:.3f}",
                     macro_pr_auc=None if r["macro_pr_auc"] is None else round(r["macro_pr_auc"], 4),
                     balanced_accuracy=round(r["balanced_accuracy"], 4)) for r in self.records]
        return pd.DataFrame(rows)


# --------------------------------------------------------------------------
# 7. Shared helpers for the classical models (M1 / M2)
# --------------------------------------------------------------------------
def tfidf_features():
    """Word 1-2 grams + char_wb 2-5 grams; text is already normalised -> lowercase=False."""
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.pipeline import FeatureUnion
    return FeatureUnion([
        ("word", TfidfVectorizer(analyzer="word", ngram_range=(1, 2), min_df=2, sublinear_tf=True,
                                 lowercase=False, token_pattern=r"(?u)<\w+>|\b\w+\b")),
        ("char", TfidfVectorizer(analyzer="char_wb", ngram_range=(2, 5), min_df=3, sublinear_tf=True,
                                 lowercase=False)),
    ])


def select_on_val(make_model, X_tr, y_tr, X_va, y_va, grid, score_fn, k):
    """Fit one model per hyper-parameter value on train, keep the best val macro-F1.
    Test is never looked at. Returns (best_model, best_value, table)."""
    best, table = None, []
    for g in grid:
        m = make_model(g).fit(X_tr, y_tr)
        s = score_fn(m, X_va)
        pred = (s >= 0).astype(int) if np.ndim(s) == 1 else np.asarray(s).argmax(1)
        f = _macro_f1(np.asarray(y_va), pred, k)
        table.append((g, round(f, 4)))
        if best is None or f > best[2]:
            best = (m, g, f)
    print("val macro-F1 per setting:", table, "-> best", best[1])
    return best[0], best[1], table
