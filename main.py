"""Late Line, Big Laugh: write one funny late-for-work excuse to /output/entry.txt.

Stdlib only, deterministic, no network, no reads outside this repo.
"""

import os

LINE = "Sorry I'm late - I got stuck behind a hearse, and it was in no hurry."


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
