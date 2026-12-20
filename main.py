"""Write the one-line sick excuse to /output/entry.txt."""

from pathlib import Path

LINE = (
    "Sorry, I can't come in today: my fever hit 39.4°C, the first target "
    "I've beaten all quarter, and HR says I have to celebrate it from bed."
)


def validate(line: str) -> str:
    """Enforce the gate contract: one line, 1-160 characters, no padding."""
    assert line == line.strip(), "entry must not have surrounding whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 160, f"entry must be 1-160 chars, got {len(line)}"
    return line


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(validate(LINE) + "\n", encoding="utf-8")
    print(f"wrote {len(LINE)}-character excuse to {output}")


if __name__ == "__main__":
    main()
