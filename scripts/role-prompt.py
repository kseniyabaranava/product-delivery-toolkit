#!/usr/bin/env python3
"""Print a role from the toolkit for use in a fresh conversation."""

import argparse
from pathlib import Path
import tomllib


def main() -> None:
    directory = Path(__file__).resolve().parents[1] / ".codex" / "agents"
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
    args = parser.parse_args()

    if args.list:
        for name, config in sorted(roles.items()):
            print(f"{name} — {config['description']}")
        return

    print(roles[args.role]["developer_instructions"].strip())
    print("\nTask\n[State the task and the decision you need.]")
    print("\nAllowed evidence\n[Provide only the relevant sanitized evidence.]")


if __name__ == "__main__":
    main()
