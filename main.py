"""Your Mug at 3:00: a text message from an empty coffee cup."""

from pathlib import Path

OUT = Path("/output/entry.txt")

TEXT = (
    "3:00 p.m. Hi, it's your mug. I've been empty since the 10:15 meeting, "
    "I'm cold, and the kettle just walked past me twice. Refill?"
)


MAX_CHARS = 160


def validate(text: str) -> str:
    """Gate guard: one text-message line of 1-160 characters at 3 p.m."""
    cleaned = " ".join(text.split())
    if not 1 <= len(cleaned) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} chars, got {len(cleaned)}")
    if "\n" in cleaned or "3:00 p.m." not in cleaned:
        raise ValueError("message must be one line sent at 3:00 p.m.")
    return cleaned


def main() -> None:
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(validate(TEXT) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
