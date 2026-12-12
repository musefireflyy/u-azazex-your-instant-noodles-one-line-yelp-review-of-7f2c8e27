"""One pack of instant noodles, rating its 2 a.m. regular.

The mug is chipped, the hour is unreasonable, and the sleep
schedule he keeps asking about is already sitting in the broth.
"""

import os
from pathlib import Path

REVIEW = (
    "\u2605\u2605\u2606\u2606\u2606 2:07 a.m., third night this week: "
    "microwaved me in the chipped 'World's Okayest Adult' mug, "
    "called it dinner, then asked ChatGPT for a sleep schedule. "
    "Sir, I am the schedule."
)


def main() -> None:
    # The gate allows at most 199 characters; fail loudly rather than
    # hand the judge a review the scorer would throw out.
    assert 1 <= len(REVIEW) <= 199, len(REVIEW)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(REVIEW + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
