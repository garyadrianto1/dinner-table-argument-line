"""Entry for the make.fun bounty "The Dinner Table Argument Line".

Writes one unpopular food opinion to entry.txt inside the directory named by
the MAKEFUN_OUTPUT_DIR environment variable, falling back to the current
working directory when that variable is unset or empty.
"""

import os
import sys

LINE = (
    "Everyone who fears MSG still eats tomatoes, cheese and mushrooms "
    "— the fear was never the powder, it was the restaurant."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    # Read-back guard: confirm the entry just written obeys the 1-180 character gate.
    import os as _guard_os
    _guard_dir = _guard_os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    with open(_guard_os.path.join(_guard_dir, "entry.txt"), encoding="utf-8") as _guard_fh:
        _guard_text = _guard_fh.read().rstrip()
    assert 1 <= len(_guard_text) <= 180
    return 0


if __name__ == "__main__":
    sys.exit(main())
