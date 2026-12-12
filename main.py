"""Entry for the make.fun bounty: The Funniest One-Line Excuse Your Wi-Fi Gave for Dropping.

Writes the one-line excuse, in the router's own voice, to
$OUTPUT_DIR/entry.txt (default /output/entry.txt).
"""

import os

# First-person denial from word one; the DHCP lease expiry at 9:41 is a
# mechanism only the router performs, and the printer carries the reversal.
TEXT = "I didn't drop you — your lease expired at 9:41 and I gave your IP to the printer. It's printing your excuse right now."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
