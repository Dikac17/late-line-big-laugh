"""Late Line, Big Laugh: write one funny late-for-work excuse to entry.txt.

Stdlib only, deterministic, no network, no reads outside this repo.

Default output is /output/entry.txt (OUTPUT_DIR overrides it). If the
primary directory cannot be created or written, the program falls back
to ./output, then to the system temp directory, and reports the fallback
on stderr -- the file content is byte-identical in every case.
"""

import os
import sys
import tempfile

LINE = "Sorry I'm late - I got stuck behind a hearse, and it was in no hurry."

DEFAULT_OUT_DIR = "/output"
OUTPUT_FILENAME = "entry.txt"
MAX_CHARS = 140


def validate_line(line: str) -> str:
    """Return the line unchanged if it is a valid single-line entry."""
    if not line or not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry line must contain no newline")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} chars, over the {MAX_CHARS} limit"
        )
    return line


def candidate_dirs() -> list[str]:
    """Output directories to try, in order of preference."""
    primary = os.environ.get("OUTPUT_DIR", DEFAULT_OUT_DIR)
    dirs = [primary]
    for fallback in (
        os.path.join(os.getcwd(), "output"),
        os.path.join(tempfile.gettempdir(), "late-line-output"),
    ):
        if fallback not in dirs:
            dirs.append(fallback)
    return dirs


def write_entry(line: str, directory: str) -> str:
    """Atomically write line (no trailing newline) and return the path."""
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, OUTPUT_FILENAME)
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    os.replace(tmp_path, path)
    return path


def main() -> int:
    line = validate_line(LINE)
    dirs = candidate_dirs()
    last_error: OSError | None = None
    for directory in dirs:
        try:
            path = write_entry(line, directory)
        except OSError as exc:
            last_error = exc
            continue
        if directory != dirs[0]:
            print(
                f"warning: primary output unavailable, wrote to {path}",
                file=sys.stderr,
            )
        return 0
    print(f"error: could not write entry: {last_error}", file=sys.stderr)
    return 1


if __name__ == "__main__":
    raise SystemExit(main())
