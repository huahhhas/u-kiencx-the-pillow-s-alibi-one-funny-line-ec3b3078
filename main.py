#!/usr/bin/env python3
"""A pillow pleads its case for one late morning."""

from pathlib import Path
import sys

CONFESSION = (
    "Guilty, but hear me out: he promised me a wash in 2019, "
    "so I held his head hostage and collected the debt in naps."
)
MAX_CHARS = 160
DEFAULT_TARGET = Path("/output/entry.txt")


def render() -> str:
    """Return the single line the judge will read, gate-checked."""
    line = " ".join(CONFESSION.split())
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"line must be 1-{MAX_CHARS} chars, got {len(line)}")
    if "\n" in line:
        raise ValueError("the alibi must stay on one line")
    return line


def deliver(destination: Path) -> None:
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(render() + "\n", encoding="utf-8")


def run(argv: list[str]) -> int:
    target = Path(argv[1]) if len(argv) > 1 else DEFAULT_TARGET
    deliver(target)
    return 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv))
