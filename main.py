"""Write one sentence that makes a stranger smile.

Reads the output directory from MAKEFUN_OUTPUT_DIR (default /output),
creates it if missing, and writes the sentence to entry.txt as UTF-8.
Deterministic: no network, no clock, no randomness.
"""

import os

SENTENCE = (
    "You look like someone who still waves at dogs from car windows, "
    "and honestly, the dogs notice."
)

OUTPUT_FILE = "entry.txt"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, OUTPUT_FILE)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(SENTENCE + "\n")


if __name__ == "__main__":
    main()
