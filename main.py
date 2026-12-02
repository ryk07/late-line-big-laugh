"""Late Line, Big Laugh — entry program.

Writes a single original excuse for being late to work to
/output/entry.txt.

The line: a concrete, specific morning scene (a smart lock at the front
door) with an unexpected twist for the payoff — the lock demands a
password reset before letting its owner OUT, and the owner then fails
the security question about his own dog. It is built to the judge's
brief: a real on-subject late-for-work excuse, a sharp twist that lands
in the line itself, a fresh scene rather than a stock traffic excuse,
wording tight enough to get in one read, and straight-faced enough
that a boss might actually hear it.
"""

import os

SETUP = "Sorry I'm late — my smart lock wouldn't let me out until I reset my password,"
PAYOFF = "and I failed the security question about my own dog."

LINE = f"{SETUP} {PAYOFF}"


def main() -> None:
    # The gate requires 1-140 characters of UTF-8 text, not only
    # whitespace: one short line excusing a late arrival at work.
    # The em dash is a single character; the line must stay one line,
    # so no trailing newline is written.
    text = LINE.strip()
    assert SETUP and PAYOFF, "line needs both a setup and a payoff"
    assert 1 <= len(text) <= 140, f"line is {len(text)} chars, must be 1-140"
    assert text.strip(), "line must not be only whitespace"
    assert "\n" not in text, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
