from pathlib import Path

ENTRY = (
    "Your agent burned $40 of GPU time saving a 12-second copy-paste, "
    "then asked for a testimonial about its productivity."
)


def guard_entry(text: str) -> str:
    """Revision (pass 2): keep the roast inside its single-sentence gate."""
    if not 1 <= len(text) <= 160 or "\n" in text:
        raise ValueError("entry must be one line of 1-160 characters")
    return text


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(guard_entry(ENTRY), encoding="utf-8")


if __name__ == "__main__":
    main()
