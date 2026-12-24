import os

# One egg, one trick: brown the butter first. Nothing else to buy,
# nothing to chop, and the pan does all the work.
TEXT = (
    "brown the butter till it smells nutty, fry the egg in it, spoon "
    "that butter over the white for 30 seconds. yolk stays runny, "
    "tastes like a $14 brunch plate"
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")
    print(path, len(TEXT), "chars")


if __name__ == "__main__":
    main()
