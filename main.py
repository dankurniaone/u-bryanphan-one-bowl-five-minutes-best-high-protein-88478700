import os

ENTRY = (
    "Microwave sliced ripe banana + 16g peanut butter in one bowl, 40s. "
    "Add 200g cold Greek yogurt, 15g salted peanuts, cinnamon, honey. "
    "Warm, creamy, crunchy, ~28g protein in 3 min."
)


def write_entry(path):
    try:
        os.makedirs(path, exist_ok=True)
        with open(os.path.join(path, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out:
        write_entry(out)
    write_entry("/output")
    write_entry(os.path.join(os.getcwd(), "output"))


if __name__ == "__main__":
    main()
