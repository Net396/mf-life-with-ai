"""Entry: one funny line about life with AI assistants, 140 max.

The joke: the assistant holds every important fact about the
speaker's life, and gets used for the smallest possible decision.
"""
import os

TEXT = (
    "My AI knows my schedule, my secrets and my deadlines — "
    "so naturally I only ask it what to have for lunch."
)


def main():
    # 140-character cap from the bounty brief.
    assert "\n" not in TEXT and len(TEXT) <= 140, len(TEXT)
    out = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
