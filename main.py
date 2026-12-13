import os

LINE = (
    "I lit him eating the last slice of Mia's birthday cake at 3 a.m. "
    "\u2014 'she'd want me strong' \u2014 and at breakfast Biscuit gets "
    "blamed for a crime he slept through."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
