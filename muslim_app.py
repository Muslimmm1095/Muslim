"""Simple CLI tool to explore username data stored in JSON files.

The application was created as a demonstration script.  It reads the
``dzhambetovmuslim21.json`` file that ships with the repository and can
produce a quick summary report or export the unique usernames to a CSV
file.  Usage examples::

    python muslim_app.py summary
    python muslim_app.py export usernames.csv

"""

from __future__ import annotations

import argparse
import csv
import json
from collections import Counter
from pathlib import Path
from typing import Iterable, List

DEFAULT_DATASET = Path(__file__).with_name("dzhambetovmuslim21.json")


def load_usernames(path: Path) -> List[str]:
    """Load a list of usernames from ``path``.

    Parameters
    ----------
    path:
        Path to a JSON file that contains a sequence of strings.

    Returns
    -------
    list[str]
        The usernames contained in the file.
    """

    with path.open("r", encoding="utf-8") as handle:
        data = json.load(handle)

    if not isinstance(data, list) or not all(isinstance(item, str) for item in data):
        raise ValueError(
            "Expected a JSON array of strings. "
            f"Got {type(data).__name__!s} with element types {[type(item) for item in data]!s}."
        )

    return data


def summarize_usernames(usernames: Iterable[str]) -> str:
    """Create a text summary from ``usernames``."""

    names = list(usernames)
    total = len(names)
    unique_names = set(names)
    counter = Counter(names)

    summary_lines = [
        "Username dataset summary",
        "========================",
        f"Total entries : {total}",
        f"Unique entries: {len(unique_names)}",
    ]

    if counter:
        summary_lines.append("")
        summary_lines.append("Top occurrences:")
        for username, occurrences in counter.most_common(5):
            summary_lines.append(f"  - {username}: {occurrences}")

    return "\n".join(summary_lines)


def export_unique_usernames(usernames: Iterable[str], target: Path) -> Path:
    """Write unique usernames to ``target`` as CSV."""

    unique_sorted = sorted(set(usernames))
    target.parent.mkdir(parents=True, exist_ok=True)

    with target.open("w", newline="", encoding="utf-8") as csv_file:
        writer = csv.writer(csv_file)
        writer.writerow(["username"])
        for username in unique_sorted:
            writer.writerow([username])

    return target


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Explore a username dataset.")
    parser.add_argument(
        "-d",
        "--dataset",
        type=Path,
        default=DEFAULT_DATASET,
        help=(
            "Path to the JSON dataset. Defaults to the bundled "
            f"'{DEFAULT_DATASET.name}'."
        ),
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    subparsers.add_parser("summary", help="Print statistics about the dataset.")

    export_parser = subparsers.add_parser(
        "export",
        help="Export unique usernames to a CSV file.",
    )
    export_parser.add_argument(
        "target",
        type=Path,
        help="Target CSV file path.",
    )

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    usernames = load_usernames(args.dataset)

    if args.command == "summary":
        print(summarize_usernames(usernames))
        return 0

    if args.command == "export":
        export_unique_usernames(usernames, args.target)
        print(f"Exported {args.target.resolve()}")
        return 0

    parser.error("No command provided")
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
