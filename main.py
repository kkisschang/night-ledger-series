"""Write the series entry to /output/entry.txt."""

from pathlib import Path


def main() -> None:
    source = Path(__file__).resolve().parent / "entry.txt"
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(source.read_text(encoding="utf-8"), encoding="utf-8")


if __name__ == "__main__":
    main()
