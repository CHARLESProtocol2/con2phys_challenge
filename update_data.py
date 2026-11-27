"""Replace data/<mouse>/ folders with the fresh copies inside data/py-files.zip.

py-files.zip contains one zip per mouse (1.zip ... 18.zip), each holding a <mouse>/ folder.
Each mouse is extracted to a temporary folder first; the old folder is only replaced
once extraction succeeded, so an interrupted run never leaves a half-written mouse.

Usage:
    python update_data.py            # all 18 mice
    python update_data.py 11 12      # only selected mice
"""
import os
import shutil
import sys
import zipfile
from pathlib import Path

DATA = Path(__file__).parent / "data"
OUTER = DATA / "py-files.zip"
TMP = DATA / "_tmp_extract"


def update_mouse(outer: zipfile.ZipFile, mouse: str) -> None:
    shutil.rmtree(TMP, ignore_errors=True)
    TMP.mkdir()
    # 1) pull the inner zip out to disk (seeking inside a compressed member is very slow)
    inner_path = Path(outer.extract(f"{mouse}.zip", TMP))
    # 2) extract its <mouse>/ folder
    with zipfile.ZipFile(inner_path) as inner:
        bad = inner.testzip()
        if bad:
            raise RuntimeError(f"mouse {mouse}: corrupt member {bad}")
        inner.extractall(TMP)
    new_dir = TMP / mouse
    # 3) replace file by file (os.replace overwrites on Windows), reporting size changes.
    #    A file that is still open elsewhere (e.g. np.load(..., mmap_mode='r') in a Jupyter
    #    kernel) is locked by Windows and cannot be overwritten -> stop with a clear message.
    old_dir = DATA / mouse
    old_dir.mkdir(exist_ok=True)
    for f in sorted(new_dir.iterdir()):
        old = old_dir / f.name
        old_size = old.stat().st_size if old.exists() else None
        flag = "" if old_size == f.stat().st_size else f"  <-- changed ({old_size} -> {f.stat().st_size} B)"
        try:
            os.replace(f, old)
        except PermissionError:
            sys.exit(f"\n{old} is locked by another program (probably a Jupyter kernel that "
                     "loaded it). Restart/shut down the kernel(s) and re-run this script.")
        print(f"   {f.name}{flag}")
    shutil.rmtree(TMP)


def main() -> None:
    with zipfile.ZipFile(OUTER) as outer:
        available = sorted((n[:-4] for n in outer.namelist() if n.endswith(".zip")), key=int)
        mice = sys.argv[1:] or available
        for m in mice:
            if m not in available:
                print(f"mouse {m}: not in {OUTER.name}, skipped")
                continue
            print(f"mouse {m}: extracting...")
            update_mouse(outer, m)
    print("done.")


if __name__ == "__main__":
    main()
