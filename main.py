"""Save and print one honest excuse for a missed deadline."""

from pathlib import Path

EXCUSE = (
    'Sorry it\'s late — I treated "almost done" as a place to live '
    "instead of a stage to pass through."
)


def main() -> None:
    folder = Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE, flush=True)


if __name__ == "__main__":
    main()
