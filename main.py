"""One Line, No Mercy: Roast Your Codebase.

Writes a single roast line to /output/entry.txt.
Standard library only; writes nothing into the repository itself.
"""

import os

LINE = (
    "Your test suite achieves 100% coverage only because every test "
    "asserts expect(true).toBe(true) while production burns in silent agony."
)


def main() -> None:
    # Gate: /output/entry.txt must be 1-180 characters of UTF-8 text.
    # The winning line is 134 characters; fail loudly instead of
    # silently writing an over-long line that the gate would refuse.
    assert 1 <= len(LINE) <= 180, f"line is {len(LINE)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
