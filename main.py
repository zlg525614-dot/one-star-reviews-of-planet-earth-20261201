from pathlib import Path
import os

REVIEW = (
    "★☆☆☆☆ Checked in naked and screaming, front desk unmanned for 4.5 billion years, "
    "and the other guests charge me rent on a rock none of them built."
)


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "entry.txt"
    output_file.write_text(f"{REVIEW}\n", encoding="utf-8")
    os.chmod(output_file, 0o644)
    print(REVIEW)


if __name__ == "__main__":
    main()
