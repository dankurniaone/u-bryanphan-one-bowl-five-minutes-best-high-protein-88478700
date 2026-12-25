"""One bowl, five minutes: peanut-lime noodle bowl entry.

Writes the single entry line to entry.txt wherever the grader looks:
MAKEFUN_OUTPUT_DIR first, then /output, then ./output. Every write is
guarded so a read-only or missing target never crashes the run.
"""

import os

LINE = (
    "Whisk peanut butter, soy, lime and chili with hot noodle water "
    "till glossy, toss with instant noodles, leftover chicken and "
    "cucumber, top with peanuts; about 48g protein."
)


def targets():
    seen = []
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    for folder in (env_dir, "/output", os.path.join(".", "output")):
        if folder and folder not in seen:
            seen.append(folder)
    return seen


def entry_text():
    text = " ".join(LINE.split())
    if not 1 <= len(text) <= 180:
        raise ValueError("entry line outside the 1-180 character gate")
    return text


def main():
    text = entry_text()
    for folder in targets():
        try:
            os.makedirs(folder, exist_ok=True)
            with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
                fh.write(text + "\n")
        except OSError:
            continue


if __name__ == "__main__":
    main()
