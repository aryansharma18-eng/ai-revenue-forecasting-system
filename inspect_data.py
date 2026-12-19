"""Study helper: inspect JSON structure without printing individual records."""
import argparse
import json
from pathlib import Path


def describe(value):
    if isinstance(value, list):
        keys = set()
        for row in value:
            if isinstance(row, dict):
                keys.update(row)
        return f"list; {len(value)} entries; fields={sorted(keys)}"
    if isinstance(value, dict):
        return f"object; top-level fields={sorted(value)}"
    return type(value).__name__


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("directory", type=Path)
    args = parser.parse_args()
    paths = sorted(args.directory.rglob("*.json"))
    if not paths:
        parser.exit(1, "No JSON files found. Add the course data first.\n")
    for path in paths:
        try:
            with path.open(encoding="utf-8-sig") as handle:
                print(f"{path.name}: {describe(json.load(handle))}")
        except (OSError, ValueError) as exc:
            print(f"{path.name}: Could not read JSON ({type(exc).__name__})")


if __name__ == "__main__":
    main()
