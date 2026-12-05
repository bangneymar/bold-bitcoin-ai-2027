"""One Line, 2027: The Bold Bitcoin and AI Call.

Writes the entry line to /output/entry.txt.
Deterministic: no network, no clock, no randomness.
"""

import os

LINE = "By June 2027, Bitcoin passes $250,000 after AI agents buy $10 billion of Bitcoin in six months \u2014 machines, not humans, set the price."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        # No trailing newline: the file holds exactly the 133-char line.
        f.write(LINE)

if __name__ == "__main__":
    main()
