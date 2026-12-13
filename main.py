#!/usr/bin/env python3
"""Write the one line I would never send my boss to /output/entry.txt."""

from pathlib import Path


def load_line() -> str:
    source = Path(__file__).with_name("entry.txt")
    return source.read_text(encoding="utf-8").strip()


def validate_line(line: str) -> str:
    """Enforce the bounty gate: exactly one non-blank line, 1-200 chars."""
    if not line:
        raise ValueError("entry.txt must not be empty or whitespace only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry.txt must contain exactly one line")
    if len(line) > 200:
        raise ValueError(f"entry.txt is {len(line)} characters; limit is 200")
    return line


def main() -> None:
    line = validate_line(load_line())
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(line + "\n", encoding="utf-8")
    print(line)


if __name__ == "__main__":
    main()
