"""A tiny inventory tracker, stored as a flat JSON file."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

DATA_FILE = Path("inventory.json")


def load_inventory() -> dict:
    if not DATA_FILE.exists():
        return {}
    return json.loads(DATA_FILE.read_text())


def save_inventory(inventory: dict) -> None:
    DATA_FILE.write_text(json.dumps(inventory, indent=2))


def add_item(name: str, quantity: int) -> dict:
    inventory = load_inventory()
    inventory[name] = inventory.get(name, 0) + quantity
    save_inventory(inventory)
    return inventory


def remove_item(name: str, quantity: int) -> dict:
    inventory = load_inventory()
    if name not in inventory:
        raise KeyError(f"No such item: {name}")
    if inventory[name] < quantity:
        raise ValueError(f"Only {inventory[name]} of '{name}' in stock, can't remove {quantity}")
    inventory[name] -= quantity
    save_inventory(inventory)
    return inventory


def _build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Tiny inventory tracker.")
    sub = parser.add_subparsers(dest="command", required=True)

    add_parser = sub.add_parser("add", help="Add stock for an item.")
    add_parser.add_argument("name")
    add_parser.add_argument("quantity", type=int)

    remove_parser = sub.add_parser("remove", help="Remove stock for an item.")
    remove_parser.add_argument("name")
    remove_parser.add_argument("quantity", type=int)

    return parser


def main() -> None:
    parser = _build_parser()
    args = parser.parse_args()

    if args.command == "add":
        print(add_item(args.name, args.quantity))
    elif args.command == "remove":
        print(remove_item(args.name, args.quantity))


if __name__ == "__main__":
    main()
