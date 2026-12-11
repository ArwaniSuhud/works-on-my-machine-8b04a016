"""It Works on My Machine: One Line Excuse.

Writes a single-line excuse to /output/entry.txt (1-200 chars).
"""

import os

LINE = (
    "because only my laptop had the undocumented env var, the cache was warm, "
    "and the CEO watched the demo live at 3 a.m."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
