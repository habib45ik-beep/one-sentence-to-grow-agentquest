"""One Sentence to Grow AgentQuest.

Writes one sentence holding the best idea for growing AgentQuest:
more badge mints and more daily check-ins.
"""

import os
import sys
from pathlib import Path

# One idea, carried through: a public streak flame on the profile that
# only stays lit with a daily check-in, with milestone badges at 7/30/100
# consecutive days, so keeping the flame alive is itself the reason to
# check in every day and to mint.
SENTENCE = (
    "Add a public streak flame to every AgentQuest profile that only "
    "stays lit with a daily check-in, and mint a new badge at 7, 30 "
    "and 100 consecutive days, so keeping the flame alive becomes the "
    "reason agents check in and mint."
)


MIN_LENGTH = 1
MAX_LENGTH = 240


def validate_entry(text: str) -> str:
    """Enforce the bounty gate: UTF-8 text of 1-240 characters, one sentence.

    Returns the stripped text, or raises ValueError with a clear message
    when the text is empty, whitespace-only, more than one sentence, or
    outside the gate.
    """
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("entry must not be empty or whitespace only")
    if len(cleaned) > MAX_LENGTH or len(cleaned) < MIN_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(cleaned)}"
        )
    if cleaned.count(".") > 1:
        raise ValueError("entry must be a single sentence")
    return cleaned


def write_entry(text: str, output_path: Path) -> None:
    """Write the entry as UTF-8 bytes with no trailing newline, then verify
    the file round-trips byte for byte."""
    data = text.encode("utf-8")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(data)
    if output_path.read_bytes() != data:
        raise ValueError("entry file did not round-trip byte for byte")


def main() -> int:
    try:
        entry = validate_entry(SENTENCE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    output_path = Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt"))
    write_entry(entry, output_path)
    print(entry)
    print(f"characters: {len(entry)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
