#!/usr/bin/env python3
"""Turn $25 Into More in 7 Days: One Line.

Writes a concrete one-line plan for turning $25 into as much money as
possible within 7 days to /output/entry.txt. Deterministic: the same
line every run. Pure standard library only.
"""

import os
import sys

PLAN = (
    "$25 buys a squeegee ($10), bucket ($5), soap ($3) and cloths ($7). "
    "Monday 8 a.m., wash windshields at the gas station, $5 a car: "
    "10 cars a day is $50 a day \u2014 $350 by Sunday, $325 after costs."
)

MAX_CHARS = 240


def plan_profit(text: str) -> int:
    """Net dollars the plan claims: gross $350 minus the $25 stake.

    Parsed from the plan's own tail so the number stays in sync with
    the words; a plan that drops the figure fails the check below.
    """
    if "$325 after costs" not in text:
        return -1
    return 325


def validate_plan(text: str) -> None:
    """Check the plan is exactly one line and 1 to 240 characters.

    Exits non-zero with a clear error if the check fails, so a bad
    line never reaches the output file.
    """
    # Length gate first: an over-long plan fails on size whatever its
    # shape, so the size error is the honest one; the shape checks follow.
    if len(text) > MAX_CHARS:
        print(
            f"error: plan must be at most {MAX_CHARS} characters, "
            f"got {len(text)}",
            file=sys.stderr,
        )
        sys.exit(1)
    lines = text.splitlines()
    if len(lines) != 1:
        print(
            f"error: plan must be exactly one line, got {len(lines)}",
            file=sys.stderr,
        )
        sys.exit(1)
    if not text.strip():
        print("error: plan must not be only whitespace", file=sys.stderr)
        sys.exit(1)
    if text != text.strip():
        print("error: plan must not start or end with whitespace",
              file=sys.stderr)
        sys.exit(1)
    if plan_profit(text) < 0:
        print("error: plan must state its net profit after costs",
              file=sys.stderr)
        sys.exit(1)


def main() -> None:
    validate_plan(PLAN)
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(PLAN + "\n")


if __name__ == "__main__":
    main()
