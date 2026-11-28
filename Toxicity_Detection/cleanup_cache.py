"""Remove regenerable files from Toxicity_Detection, keep code, metrics, models, predictions, figures, splits.

    python cleanup_cache.py            # dry run: list what would be deleted (nothing is deleted)
    python cleanup_cache.py --apply    # delete

Deleted (all are re-created automatically when a notebook runs again):
  * <LANG>/shared_embeddings/**/*.npz        cached M4 sentence embeddings
  * */M3_FastText/**/models/*_train.txt, *_val.txt   fastText training text files
  * every .ipynb_checkpoints/ folder         Jupyter autosave copies
  * every __pycache__/ folder                Python bytecode cache
Never touched: *.ipynb, *.py, *.md, metrics/, predictions/, figures/, models/ weights & configs, splits/, data.
"""
import argparse
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def targets():
    files, dirs = [], []
    for p in ROOT.rglob("*.npz"):
        if "shared_embeddings" in p.relative_to(ROOT).parts:
            files.append(p)
    for p in ROOT.rglob("*.txt"):
        rel = p.relative_to(ROOT).parts
        if any(part.startswith("M3_FastText") for part in rel) and "models" in rel \
                and (p.name.endswith("_train.txt") or p.name.endswith("_val.txt")):
            files.append(p)
    for name in (".ipynb_checkpoints", "__pycache__"):
        dirs += [d for d in ROOT.rglob(name) if d.is_dir()]
    dirs = [d for d in dirs if not any(o != d and o in d.parents for o in dirs)]   # outermost only
    files = [f for f in files if not any(d in f.parents for d in dirs)]
    return sorted(set(files)), sorted(set(dirs))


def size(p: Path) -> int:
    return p.stat().st_size if p.is_file() else sum(f.stat().st_size for f in p.rglob("*") if f.is_file())


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true", help="actually delete (default: dry run)")
    a = ap.parse_args()
    files, dirs = targets()
    groups = {"embedding cache (.npz)": [f for f in files if f.suffix == ".npz"],
              "fastText train/val .txt": [f for f in files if f.suffix == ".txt"],
              ".ipynb_checkpoints/": [d for d in dirs if d.name == ".ipynb_checkpoints"],
              "__pycache__/": [d for d in dirs if d.name == "__pycache__"]}
    total = 0
    for g, items in groups.items():
        s = sum(size(i) for i in items)
        total += s
        print(f"{g:26s} {len(items):4d} items  {s / 1e6:9.1f} MB")
        for i in items[:5]:
            print("    ", i.relative_to(ROOT))
        if len(items) > 5:
            print(f"     ... and {len(items) - 5} more")
    print(f"{'TOTAL':26s} {'':4s}        {total / 1e6:9.1f} MB")
    if not a.apply:
        print("\nDry run - nothing deleted. Run again with --apply to delete these.")
        return
    for f in files:
        f.unlink(missing_ok=True)
    for d in dirs:
        shutil.rmtree(d, ignore_errors=True)
    for d in sorted(ROOT.rglob("shared_embeddings"), reverse=True):   # drop now-empty cache folders
        for sub in sorted(d.rglob("*"), reverse=True):
            if sub.is_dir() and not any(sub.iterdir()):
                sub.rmdir()
    left = targets()
    print(f"\nDeleted. Remaining matches: {len(left[0]) + len(left[1])} (should be 0).")


if __name__ == "__main__":
    main()
