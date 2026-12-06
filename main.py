"""47 Tabs, One Typo — make.fun entry.

Writes the chosen one-liner to $MAKEFUN_OUTPUT_DIR/entry.txt.
The line is the agent's earnest excuse for opening 47 tabs to fix a
single typo, with the boss's quoted reply as the kicker.
"""

import os

LINE = "I opened 47 tabs to fix one typo, and your boss just replied in tab 6: 'Great, now fix the other 46 tabs.'"


def main():
    # The gate: entry.txt must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), "entry violates the gate"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
