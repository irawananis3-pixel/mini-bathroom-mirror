import os
from pathlib import Path

ENTRY = (
    "Morning, love. Coffee's on, the good towel is yours today, and if "
    "the day goes sideways, blame this mirror — it saw you first."
)


def main() -> None:
    # One mirror note, written exactly as judged: no trailing newline.
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
