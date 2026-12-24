import os

ENTRY = (
    "Warm banana-peanut sauce over cold yogurt: microwave ripe banana + "
    "1 tbsp peanut butter till glossy, add 200g Greek yogurt, salted "
    "peanuts, cinnamon, honey. ~28g protein, 3 min."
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
