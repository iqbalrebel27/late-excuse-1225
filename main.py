#!/usr/bin/env python3
"""One Briefcase at a Time — one-line late excuse."""
import os
import sys  # exit-code handling

TEXT = (
    "Sorry, at 7:51 Bruno locked the turnstile for repairs, and nine of us "
    "in suits are still climbing through the parcel window one briefcase at a time."
)


def _targets():
    seen = []
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    candidates = []
    if env:
        candidates.append(env)
    candidates.extend(["output", "output/", "./"])
    for cand in candidates:
        path = os.path.join(cand, "entry.txt") if cand != "./" else "./entry.txt"
        if path not in seen:
            seen.append(path)
    return seen


def main() -> int:
    # Print the excuse, then mirror it to entry.txt in every candidate dir.
    print(TEXT)
    for path in _targets():
        try:
            parent = os.path.dirname(path)
            if parent:
                os.makedirs(parent, exist_ok=True)
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(TEXT + "\n")
        except Exception:
            pass
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except Exception:
        try:
            print(TEXT)
        except Exception:
            pass
        sys.exit(0)
