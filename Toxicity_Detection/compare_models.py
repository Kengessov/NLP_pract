"""Compare M1-M5 for one language and check that the comparison is valid.

    python compare_models.py KK            (run from Toxicity_Detection/)
    python compare_models.py KK --split val
    python compare_models.py RU --sub improved      (RU/EN improved notebooks)

Writes <LANG>/comparison_<split>.csv. Prints a WARNING when models were evaluated
on different data (different n / class supports / dataset fingerprint) or in
FAST_DEV_RUN mode - those numbers must not be put in one table.
"""
import argparse
import json
from pathlib import Path

import pandas as pd


def load(lang_dir: Path, sub: str = ""):
    rows = []
    pattern = f"M*/{sub}/metrics/summary.json" if sub else "M*/metrics/summary.json"
    for f in sorted(lang_dir.glob(pattern)):
        for r in json.loads(f.read_text(encoding="utf-8")):
            data = r.get("data") or {}
            ci = r.get("macro_f1_ci95")
            rows.append(dict(
                model=r["model"], stage=r["stage"], split=r["split"], n=r["n"],
                macro_f1=round(r["macro_f1"], 4),
                ci95=f"{ci[0]:.3f}-{ci[1]:.3f}" if ci else "",
                macro_pr_auc=None if r.get("macro_pr_auc") is None else round(r["macro_pr_auc"], 4),
                balanced_acc=round(r["balanced_accuracy"], 4),
                **{f"f1_{k}": round(v["f1"], 3) for k, v in r["per_class"].items()},
                supports="/".join(str(v["support"]) for v in r["per_class"].values()),
                data_fp=data.get("label_fingerprint", "?(legacy)"),
                fast_dev_run=r.get("fast_dev_run", False),
                source=str(f.relative_to(lang_dir)),
            ))
    return pd.DataFrame(rows)


def check(df: pd.DataFrame) -> list[str]:
    warns = []
    for (stage, split), g in df.groupby(["stage", "split"]):
        if g["supports"].nunique() > 1 or g["n"].nunique() > 1:
            detail = ", ".join(f"{m}: n={n} ({s})" for m, n, s in zip(g["model"], g["n"], g["supports"]))
            warns.append(f"{stage}/{split}: models were evaluated on DIFFERENT rows -> {detail}")
        fps = set(g["data_fp"]) - {"?(legacy)"}
        if len(fps) > 1:
            warns.append(f"{stage}/{split}: different dataset fingerprints {sorted(fps)}")
        if (g["data_fp"] == "?(legacy)").any() and fps:
            warns.append(f"{stage}/{split}: mix of legacy (no fingerprint) and new runs")
    if df["fast_dev_run"].any():
        warns.append("FAST_DEV_RUN results present: " + ", ".join(sorted(set(df.loc[df.fast_dev_run, "model"]))))
    return warns


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("lang", choices=["EN", "KK", "RU"])
    ap.add_argument("--split", default="test", choices=["val", "test", "official_test"])
    ap.add_argument("--root", default=".", help="Toxicity_Detection folder")
    ap.add_argument("--sub", default="", help='e.g. "improved" for RU/EN improved runs (M*/improved/metrics)')
    a = ap.parse_args()
    lang_dir = Path(a.root) / a.lang
    df = load(lang_dir, a.sub)
    if df.empty:
        raise SystemExit(f"no summary.json under {lang_dir}")
    view = df[df["split"] == a.split].sort_values(["stage", "macro_f1"], ascending=[True, False])
    pd.set_option("display.width", 200, "display.max_columns", 30)
    print(view.drop(columns=["source"]).to_string(index=False))
    out = lang_dir / f"comparison_{a.split}{'_' + a.sub if a.sub else ''}.csv"
    view.to_csv(out, index=False, encoding="utf-8-sig")
    print("\nsaved", out)
    w = check(df)
    print("\n" + ("\n".join("WARNING " + x for x in w) if w else "OK: all models evaluated on identical rows."))
