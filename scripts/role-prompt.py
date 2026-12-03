#!/usr/bin/env python3
"""Print a role from the toolkit for use in a fresh conversation."""

import argparse
from pathlib import Path
import tomllib


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    directory = root / ".codex" / "agents"
    roles = {}
    for path in sorted(directory.glob("*.toml")):
        with path.open("rb") as file:
            config = tomllib.load(file)
        name = config["name"]
        if name in roles:
            raise SystemExit(f"Duplicate role definition: {name}")
        roles[name] = config

    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--list", action="store_true", help="List role names and descriptions")
    mode.add_argument("--role", choices=sorted(roles), help="Print one copy-ready role prompt")
    mode.add_argument("--demo", action="store_true", help="Print the complete catalog demo prompt")
    args = parser.parse_args()

    if args.list:
        for name, config in sorted(roles.items()):
            print(f"{name} — {config['description']}")
        return

    role = args.role
    task = "[State the task and the decision you need.]"
    evidence = "[Provide only the relevant sanitized evidence.]"
    if args.demo:
        role = "business_analyst"
        exercise = root / "EXERCISE.md"
        if role not in roles or not exercise.is_file():
            parser.error("--demo needs EXERCISE.md and the business analyst role from the full Toolkit repository")
        task = (
            "Review the synthetic importer brief. Use only its brief and evidence. "
            "Return the agreed rules, unresolved owner decisions and testable acceptance criteria. "
            "Flag any assumptions and keep the review read-only."
        )
        evidence = exercise.read_text(encoding="utf-8").strip()

    print(roles[role]["developer_instructions"].strip())
    print(f"\nTask\n{task}")
    print(f"\nAllowed evidence\n{evidence}")


if __name__ == "__main__":
    main()
