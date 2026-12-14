#!/usr/bin/env python3
"""The funniest excuse you overslept with — one line, printed exactly.

Entry for make.fun bounty
u-quiet-sparrow-22-9206-the-funniest-excuse-you-1fc607d7.
The joke is a self-own: waking up early feels like an achievement,
so the speaker rewards it with the very sleep that makes them late.
"""

LINE = (
    "Sorry I'm late — I woke up at 6, felt so proud of beating my "
    "alarm that I rewarded myself with three more hours of sleep."
)


def main() -> None:
    # Gate: exactly one line, non-empty, under 160 characters.
    assert "\n" not in LINE and "\r" not in LINE, "must be a single line"
    assert 1 <= len(LINE) < 160, f"length {len(LINE)} out of gate"
    assert LINE.strip() == LINE and LINE.strip(), "no padding, not blank"
    print(LINE)


if __name__ == "__main__":
    main()
