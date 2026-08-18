import json

import pytest

import inventory


@pytest.fixture(autouse=True)
def isolated_data_file(tmp_path, monkeypatch):
    monkeypatch.setattr(inventory, "DATA_FILE", tmp_path / "inventory.json")
    yield


def test_add_item_creates_new_entry():
    result = inventory.add_item("widget", 5)
    assert result == {"widget": 5}


def test_add_item_accumulates_quantity():
    inventory.add_item("widget", 5)
    result = inventory.add_item("widget", 3)
    assert result == {"widget": 8}


def test_remove_item_decrements_quantity():
    inventory.add_item("widget", 5)
    result = inventory.remove_item("widget", 2)
    assert result == {"widget": 3}


def test_remove_item_missing_raises_key_error():
    with pytest.raises(KeyError):
        inventory.remove_item("nonexistent", 1)


def test_remove_item_over_stock_raises_value_error():
    inventory.add_item("widget", 2)
    with pytest.raises(ValueError):
        inventory.remove_item("widget", 5)


def test_save_inventory_persists_to_disk():
    inventory.add_item("widget", 5)
    on_disk = json.loads(inventory.DATA_FILE.read_text())
    assert on_disk == {"widget": 5}
