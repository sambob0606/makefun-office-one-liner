"""The Office One-Liner Open — one joke about office life.

Writes a single office joke to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
Stdlib only, fully deterministic: the same text on every run.
"""

import os

JOKE = (
    "My boss said to treat the office like home, "
    "so now I leave my dishes in the sink and nap at two."
)


def main() -> None:
    # The gate accepts 1-280 characters of non-blank UTF-8 text; enforce it here.
    assert 1 <= len(JOKE.strip()) <= 280, "joke must be 1-280 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(f"Wrote {len(JOKE)} characters to {path}")


if __name__ == "__main__":
    main()
