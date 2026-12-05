"""One Emoji for the Market Today.

Writes exactly one emoji -- the market, fast asleep -- to /output/entry.txt.
Today is Sunday 2026-12-06: the stock markets are closed, so the market
is asleep. No words, no spaces, no trailing newline.

Pick rationale (polish pass): alternatives weighed were 🛌 (still in bed --
funny, but reads as rest/hotel as easily as a closed market), 💤 (sleeping,
but no face and generic to any quiet day), 🌙 (night, not Sunday-specific)
and 😪 (merely drowsy rather than out cold). 😴 wins: it reads at a glance
as fast asleep, the joke lands on the true fact that the market is closed
today, and it could only be the pick for a day the market is not open.
"""

import os

EMOJI = "\U0001F634"  # 😴 Sleeping Face

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
