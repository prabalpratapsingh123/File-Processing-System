"""Command-line interface for processing a local file."""

import argparse
import json
from collections.abc import Sequence
from pathlib import Path

from src.errors import FileProcessingError
from src.main import process_file


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Validate a file and return its record count.",
    )
    parser.add_argument("file_path", type=Path, help="Path to the input file")
    parser.add_argument(
        "--type",
        dest="file_type",
        help="File type override; defaults to the file extension",
    )
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    file_type = args.file_type or args.file_path.suffix.lstrip(".")

    try:
        file_content = args.file_path.read_text(encoding="utf-8")
        result = process_file(file_type, file_content)
    except (OSError, FileProcessingError) as exc:
        print(f"Error: {exc}")
        return 1

    print(json.dumps(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
