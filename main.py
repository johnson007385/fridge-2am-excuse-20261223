"""The 2 AM Fridge Excuse — make.fun entry.

The brief: one line, at most 15 words, in the smart fridge's own voice,
excusing itself at 2 AM when every snack is gone. The gate accepts
1-100 characters in /output/entry.txt.

The joke I settled on gives the fridge a failed job (it guarded the
snacks all day) and a culprit it cannot arrest (midnight-you, caught
in the fridge light). That is helplessness plus a concrete scene,
rather than a pun about being empty.
"""

import os

# Fourteen words: inside the 15-word brief and the 100-character gate.
EXCUSE = (
    "I guarded them all day; midnight-you ate them "
    "in my light, making eye contact."
)


def output_path():
    """The grader reads /output/entry.txt; locally fall back to ./output."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return "/output/entry.txt"
    os.makedirs("output", exist_ok=True)
    return os.path.join("output", "entry.txt")


def main():
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")
    print(EXCUSE)


if __name__ == "__main__":
    main()
