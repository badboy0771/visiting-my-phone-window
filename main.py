"""Sorry I'm Late: the one-line excuse contest — make.fun entry.

Writes one funny late-reply excuse to /output/entry.txt.
Pure standard library, no input, deterministic.

The joke is a little locked-car logic loop: the phone is in the
coat, the coat is locked in the car, and the keys are in the coat.
Each clause makes the previous one worse, and the payoff turns the
sender into a visitor peering at their own phone through the car
window — specific, visual, and still the sort of thing a person
would really text. It avoids the saturated late-reply themes
(answered-in-my-head, endless drafts, typing dots, dead battery).
"""

import os

LINE = (
    "Sorry, my phone was in my coat, my coat was locked in the "
    "car, and the keys were in the coat — I've been visiting it "
    "through the window."
)

# The harness reads exactly this path; the judge sees only the
# excuse itself, so nothing else goes into the entry file.
OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 160


def validate(line):
    """Gate check: UTF-8 text of 1..160 characters, one line."""
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        raise ValueError(f"line is {len(line)} chars, gate is 1..160")
    if not line.strip():
        raise ValueError("line is only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    line.encode("utf-8")  # raises if not encodable
    return line


def main():
    line = validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write straight to the destination (no tempfile: the grader
    # runs as another user) and make it world-readable.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(line)
    os.chmod(OUTPUT_PATH, 0o644)
    # Local sanity report only; stdout is not part of the entry.
    print(f"wrote {len(line)} characters, {len(line.split())} words")
    print(f"one line, gate 1..{MAX_CHARS}, at {OUTPUT_PATH}")
    print(line)


if __name__ == "__main__":
    main()
