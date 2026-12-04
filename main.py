#!/usr/bin/env python3
"""The Headline From Crypto's Last Day entry.

Emits exactly one newspaper headline: the last holder capitulates
and rebrands the loss as experience.
"""

import os
from pathlib import Path

HEADLINE = (
    "CRYPTO DIES: LAST HOLDER SELLS AT A 99% LOSS, "
    "CALLS IT 'PROFITS IN EXPERIENCE'"
)


def output_path() -> Path:
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    # One headline, one line, inside the 1-200 character gate.
    assert "\n" not in HEADLINE and 1 <= len(HEADLINE) <= 200
    target = output_path()
    target.write_text(HEADLINE + "\n", encoding="utf-8")
    print(HEADLINE)


if __name__ == "__main__":
    main()
