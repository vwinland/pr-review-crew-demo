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


def export_snapshot(name: str) -> Path:
    snapshot_path = Path("snapshots/" + name + ".json")
    snapshot_path.parent.mkdir(exist_ok=True)
    snapshot_path.write_text(json.dumps(load_inventory(), indent=2))
    return snapshot_path


def restore_snapshot(name: str) -> dict:
    snapshot_path = Path("snapshots/" + name + ".json")
    inventory = json.loads(snapshot_path.read_text())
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

    snapshot_parser = sub.add_parser("snapshot", help="Save the current inventory under a name.")
    snapshot_parser.add_argument("name")

    restore_parser = sub.add_parser("restore", help="Restore the inventory from a saved snapshot.")
    restore_parser.add_argument("name")

    return parser


def main() -> None:
    parser = _build_parser()
    args = parser.parse_args()

    if args.command == "add":
        print(add_item(args.name, args.quantity))
    elif args.command == "remove":
        print(remove_item(args.name, args.quantity))
    elif args.command == "snapshot":
        print(export_snapshot(args.name))
    elif args.command == "restore":
        print(restore_snapshot(args.name))


if __name__ == "__main__":
    main()
