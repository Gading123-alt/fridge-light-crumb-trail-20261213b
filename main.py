import os

TEXT = (
    "Maya's last birthday cheesecake slice at 3:07 a.m., with 'just "
    "evening it out' — blame Leo at breakfast; I'm the light, and your chin "
    "kept the crumb trail."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
