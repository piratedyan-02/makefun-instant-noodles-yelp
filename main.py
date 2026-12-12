#!/usr/bin/env python3
"""Write one instant-noodles Yelp review to /output/entry.txt.

Entry for the make.fun bounty "Your Instant Noodles' One-Line Yelp Review of
Your Life Choices" ($2, https://make.fun/bounty/u-azazex-your-instant-noodles-one-line-yelp-review-of-7f2c8e27),
by @piratedyan-02. Fixed deterministic line, 169/199 characters.
"""
import os
from pathlib import Path

LINE = "★★☆☆☆ Third packet this week, boiled at 2 a.m. in the same unwashed mug, assignment due at nine still untouched. I'm not dinner — I'm a cry for help, now with seasoning."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
