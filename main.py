#!/usr/bin/env python3
"""Write the handover text to the grader's output file.

The text lives in handover.txt beside this file. This program only
validates and copies it, so the graded run is deterministic and needs
no network.
"""

import os
import sys

MAX_CHARS = 1000


def load_text() -> str:
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "handover.txt")
    try:
        with open(path, encoding="utf-8") as handle:
            return handle.read()
    except FileNotFoundError:
        raise SystemExit(f"handover.txt not found next to main.py ({path})")
    except UnicodeDecodeError as exc:
        raise SystemExit(f"handover.txt is not valid UTF-8: {exc}")


def normalize(text: str) -> str:
    """Return the exact text to submit, with outer white space removed.

    A whole handover of exactly 1000 characters saved with an editor's
    trailing newline would fail the 1-to-1000 gate if copied byte for
    byte, so the limit is applied to the trimmed text that is actually
    written, and nothing is added back after it.
    """
    return text.strip()


def validate(text: str) -> None:
    if not text:
        raise SystemExit("handover.txt is empty or only white space")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"handover.txt is {len(text)} characters; the gate allows "
            f"1 to {MAX_CHARS}"
        )
    # The judge's brief rewards a short text with no link, and control
    # characters could smuggle invisible lines past a reader.
    lowered = text.lower()
    if "http://" in lowered or "https://" in lowered or "www." in lowered:
        raise SystemExit("handover.txt must not contain a link")
    for ch in text:
        if (ord(ch) < 0x20 and ch not in "\n\t") or ord(ch) == 0x7F:
            raise SystemExit(
                f"handover.txt contains control character U+{ord(ch):04X}"
            )
    if not text.splitlines()[-1].strip():
        raise SystemExit("handover.txt must end with a non-empty final line")


def write_output(text: str) -> str:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    output_path = os.path.join(output_dir, "entry.txt")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(output_path, "w", encoding="utf-8", newline="") as handle:
            handle.write(text)
        os.chmod(output_path, 0o644)
    except OSError as exc:
        raise SystemExit(f"could not write {output_path}: {exc}")
    return output_path


def main() -> int:
    text = normalize(load_text())
    validate(text)
    write_output(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
