#!/usr/bin/env python3
"""Update the PROFILE-PULSE block in README.md from profile-status.json."""

from __future__ import annotations

import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
README = ROOT / "README.md"
STATUS = ROOT / "profile-status.json"
START = "<!-- PROFILE-PULSE:START -->"
END = "<!-- PROFILE-PULSE:END -->"


def escape_cell(value: str) -> str:
    return value.replace("|", "\\|").replace("\n", " ").strip()


def main() -> int:
    try:
        data = json.loads(STATUS.read_text(encoding="utf-8"))
        readme = README.read_text(encoding="utf-8")
    except (OSError, json.JSONDecodeError) as exc:
        print(f"Unable to read profile data: {exc}", file=sys.stderr)
        return 1

    missing = [
        key
        for key in ("building", "next_milestone", "learning_focus", "open_to", "last_updated")
        if not data.get(key)
    ]
    if missing:
        print(f"Missing required field(s): {', '.join(missing)}", file=sys.stderr)
        return 1

    if START not in readme or END not in readme:
        print("README markers were not found.", file=sys.stderr)
        return 1

    block = "\n".join(
        [
            START,
            "| Signal | Current status |",
            "| --- | --- |",
            f"| **Building** | {escape_cell(data['building'])} |",
            f"| **Next milestone** | {escape_cell(data['next_milestone'])} |",
            f"| **Learning focus** | {escape_cell(data['learning_focus'])} |",
            f"| **Open to** | {escape_cell(data['open_to'])} |",
            f"| **Last updated** | {escape_cell(data['last_updated'])} |",
            END,
        ]
    )

    before, remainder = readme.split(START, 1)
    _, after = remainder.split(END, 1)
    updated = before + block + after
    README.write_text(updated, encoding="utf-8")
    print("README profile pulse updated.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
