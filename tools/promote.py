#!/usr/bin/env python3
"""Move verified translations from .cache/ko-staging/ into data/ko/.

  python3 tools/promote.py [paths under .cache/ko-staging ...]   (default: all)

Each page is checked with verify.py first; failing pages stay in staging.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import verify  # noqa: E402

ROOT = verify.ROOT
STAGING = verify.STAGING
KO = verify.KO


def main(args: list[str]) -> int:
    targets = [Path(a).resolve() for a in args] or [STAGING]
    files: list[Path] = []
    for t in targets:
        files += sorted(t.rglob("*.md")) if t.is_dir() else [t]
    moved = kept = 0
    for f in files:
        errors, _ = verify.check(f)
        if errors:
            kept += 1
            print(f"kept (fails verify): {f.relative_to(STAGING)}")
            continue
        dest = KO / f.relative_to(STAGING)
        dest.parent.mkdir(parents=True, exist_ok=True)
        f.replace(dest)
        moved += 1
    print(f"promoted {moved}, kept {kept}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
