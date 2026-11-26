"""Funniest Sign on a Haunted Server Room Door.

One line, written to /output/entry.txt (or wherever the grader points us).
The sign on the door of a haunted server room.
"""

import os
from pathlib import Path

ENTRY_TEXT = "The ghost in this room is the on-call engineer. It never left. Neither will you."


def resolve_output_path() -> Path:
    """Pick where the entry text goes.

    Order: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR
    -> /output/entry.txt -> ./entry.txt as a last resort.
    """
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        candidate = Path(entry_out)
        if candidate.is_dir() or entry_out.endswith(os.sep):
            return candidate / "entry.txt"
        return candidate

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return Path(output_dir) / "entry.txt"

    return Path("/output/entry.txt")


def write_entry(path: Path) -> Path:
    """Write the sign with no trailing newline, creating parents as needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY_TEXT, encoding="utf-8")
    return path


def main() -> None:
    target = resolve_output_path()
    try:
        write_entry(target)
    except OSError:
        # The grader's filesystem may be read-only outside /output;
        # fall back to the current working directory as a last resort.
        write_entry(Path.cwd() / "entry.txt")


if __name__ == "__main__":
    main()
