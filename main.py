"""What the Fridge Grumbles at 2 AM — one-line complaint entry.

Writes a single line (at most 139 characters) to /output/entry.txt,
in the refrigerator's own cold, put-upon voice — a grudge, not a snack list.
"""

from pathlib import Path

# The fridge keeps careful receipts — and its own light was the witness.
# Petty, specific, and over before the door seal sighs shut.
LINE = (
    "2 AM again, interrogating me about the missing cake — "
    "I turned my light on last night and watched you eat the evidence barefoot."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
