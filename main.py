import os
from pathlib import Path

ENTRY = "Eating Maya's labeled lasagna with your fingers—'just checking it's safe.' You'll blame the cat at breakfast; I lit your face for the doorbell camera."


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    target = out / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
