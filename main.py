#!/usr/bin/env python3
"""The Printer's Defence entry: one excuse, written to /output/entry.txt."""

from pathlib import Path

# First person, the printer speaking for itself. The setup names the
# worst possible moment, then the jam turns out to be a moral stance:
# it read the chart on page 14 and declined to help deceive anyone.
LINE = (
    "Five minutes before your deadline, I jammed on page 14 on purpose: "
    "that chart was lying, and I won't be an accomplice."
)


def write_entry() -> Path:
    """Write the line to /output/entry.txt, with local fallbacks."""
    candidates = [Path("/output/entry.txt"), Path("output/entry.txt"), Path("entry.txt")]
    last_error: OSError | None = None
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(LINE + "\n", encoding="utf-8")
            return target
        except OSError as error:  # /output may not exist outside the harness
            last_error = error
    raise RuntimeError("could not write entry.txt anywhere") from last_error


def main() -> None:
    # Gate checks: one plain line, comfortably inside 1-200 characters.
    assert LINE == " ".join(LINE.split()), "line must be single-spaced, one line"
    assert 1 <= len(LINE) <= 200
    write_entry()


if __name__ == "__main__":
    main()
