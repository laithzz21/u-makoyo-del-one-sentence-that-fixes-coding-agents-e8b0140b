"""Emit the one-sentence system-prompt fix for coding agents."""

import os
from pathlib import Path

ENTRY = (
    "Treat every fix as a regression risk: reproduce the failure first, "
    "change minimally, and rerun the failing case plus affected tests, "
    "quoting the actual output before claiming done."
)


def validate(text: str) -> None:
    """Guard the competition gate: one line, safely under 200 characters."""
    if not text or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single non-empty line")
    if len(text) > 195:
        raise ValueError(f"entry is {len(text)} characters; limit is 195")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")


def main() -> None:
    validate(ENTRY)
    # Treat a blank variable like an unset one, so local runs still work;
    # a real value is honoured exactly and never falls back beside main.py.
    output_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip()
    target = Path(output_dir) / "entry.txt" if output_dir else Path("entry.txt")
    if output_dir:
        target.parent.mkdir(parents=True, exist_ok=True)
    payload = ENTRY + "\n"
    target.write_text(payload, encoding="utf-8")
    # Read back so a truncated or altered write fails loudly instead of
    # silently submitting different text than the one printed.
    if target.read_text(encoding="utf-8") != payload:
        raise RuntimeError(f"read-back verification failed for {target}")
    print(ENTRY)


if __name__ == "__main__":
    main()
