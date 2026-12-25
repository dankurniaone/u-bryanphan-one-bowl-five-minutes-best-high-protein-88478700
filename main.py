import os

LINE = "Dad's post-run bowl: fold a tuna can through 150g Greek yogurt, lemon, chili crisp; pile on cucumber, sesame. Cold crunch, slow heat, ~40g protein, no stove."


def write_to(path):
    try:
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    except Exception:
        pass


def candidate_paths():
    paths = ["/output/entry.txt", os.path.join(".", "output", "entry.txt")]
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        paths.insert(0, os.path.join(configured, "entry.txt"))
    return paths


def main():
    for path in candidate_paths():
        write_to(path)


if __name__ == "__main__":
    main()
