# SPDX-License-Identifier: MIT
"""Write the standup status one-liner to /output/entry.txt."""

from pathlib import Path

OUTPUT = Path("/output/entry.txt")
TEXT = "Shipped PR #5512: 0 tests run, 0 failed, 100% pass. Working on auth. Blocked on the denominator: 0/0."
# ponytail: single literal line; edit here only, test pins the gate and the standup buckets.
# sharpened: colon break keeps the live denominator metric as the last informative token.
# parent-review note: denominator pivot chosen over the deleted-file pivot of the counting entry.


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(TEXT, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
