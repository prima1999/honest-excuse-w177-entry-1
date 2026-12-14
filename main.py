"""The Honest Excuse: one confession for a boss, no traffic, no sick pet."""

from pathlib import Path

EXCUSE = "Sorry boss, I got your 'quick task, due Friday' on Monday, told myself twenty minutes meant I could start anytime, spent Tuesday renaming the empty file 'final', Wednesday clearing easy emails to look busy, Thursday rehearsing this, and somehow 'anytime' became Friday night."
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(EXCUSE + "\n", encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()  # Twenty minutes, starting anytime now.
