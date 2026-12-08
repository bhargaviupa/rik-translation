#!/usr/bin/env python3
"""Extract any part of a Ṛk from the dataset (dataset/out/rigveda.sqlite; made by `python3 -m rv dataset`).

  python3 tools/site/extract.py 3.62.10                       # all parts, text
  python3 tools/site/extract.py 3.62.10-12 --parts samhita,english
  python3 tools/site/extract.py 3.62 --parts english --format json
Parts: samhita pada bhashya summary pratipada bhavartha english vishesha grammar (intro: --parts intro, sūkta-level).
Sanskrit parts print Devanagari and transliteration (--no-dev / --no-iast to drop one). Reads only."""
import argparse, json, re, sqlite3, sys
from pathlib import Path

ALL = ["samhita", "pada", "bhashya", "summary", "pratipada", "bhavartha", "english", "vishesha", "grammar"]
ORDER = ["intro"] + ALL


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("address", help="M.S.R, M.S.R-R2 or M.S (a whole sūkta); an optional 'RV ' in front")
    ap.add_argument("--parts", default=",".join(ALL))
    ap.add_argument("--format", choices=["text", "json"], default="text")
    ap.add_argument("--no-dev", action="store_true"); ap.add_argument("--no-iast", action="store_true")
    ap.add_argument("--db", default=str(Path(__file__).resolve().parents[2] / "dataset" / "out" / "rigveda.sqlite"))
    a = ap.parse_args()
    m = re.fullmatch(r"\s*(?:RV\s*)?(\d+)\.(\d+)(?:\.(\d+)(?:\s*[-–]\s*(\d+))?)?\s*", a.address, re.I)
    if not m:
        sys.exit("address must look like 3.62.10, 3.62.10-12 or 3.62")
    mand, suk = int(m[1]), int(m[2])
    lo = int(m[3]) if m[3] else None
    hi = int(m[4]) if m[4] else lo
    parts = [p for p in a.parts.split(",") if p]
    bad = [p for p in parts if p not in ORDER]
    if bad:
        sys.exit(f"unknown part(s) {bad}; choose from {ORDER}")
    db = sqlite3.connect(f"file:{a.db}?mode=ro", uri=True)
    rows = db.execute("select rk,rk_to,kind,seq,en,sa,sa_iast from units where mandala=? and sukta=? order by seq", (mand, suk)).fetchall()
    out = {}
    for rk, rk_to, kind, seq, en, sa, ia in rows:
        if kind not in parts:
            continue
        if kind != "intro" and lo is not None:
            top = rk_to or rk
            if rk is None or top < lo or rk > hi:
                continue
        if kind == "intro" and lo is not None:
            continue
        key = f"{mand}.{suk}.{rk}" + (f"-{rk_to}" if rk_to and rk_to != rk else "") if rk is not None else f"{mand}.{suk}"
        d = out.setdefault(key, {})
        t = {}
        if sa and not a.no_dev:
            t["devanagari"] = sa
        if ia and not a.no_iast:
            t["transliteration"] = ia
        if en:
            t["text"] = en
        if t:
            d.setdefault(kind, []).append(t)
    if not out:
        sys.exit("nothing found: check the address and the dataset")
    if a.format == "json":
        print(json.dumps(out, ensure_ascii=False, indent=1))
        return
    for key, d in out.items():
        print(f"RV {key}\n{'=' * (3 + len(key))}\n")
        for kind in ORDER:
            for t in d.get(kind, []):
                print(f"[{kind}]")
                for f in ("devanagari", "transliteration", "text"):
                    if t.get(f):
                        print(t[f].strip() + "\n")


if __name__ == "__main__":
    main()
