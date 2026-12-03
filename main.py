"""The Microwave's Best Excuse entry.

Writes a one-line excuse, spoken by the microwave itself, to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).

The appliance is deadpan about its own failure: it spun for three
minutes straight and the middle is still frozen — and instead of
apologising it declares that a lifestyle choice it refuses to
explain. The punch lands on the last word. 140 characters — inside
the 280-character gate, spoken in the appliance's own deadpan voice.
"""

import os

ENTRY = (
    "I spun for three minutes straight and the middle is still frozen. "
    "That is not a malfunction, that is a lifestyle choice I refuse to explain."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
