"""
Unit tests for transaction extraction, stock availability checks, and validation.
"""
import pytest
from dukalens.data_store import DataStore
from dukalens.transaction_parser import TransactionParser


@pytest.fixture
def store():
    return DataStore()


@pytest.fixture
def parser(store):
    return TransactionParser(store)


def test_parse_kiswahili_milk_sale(parser):
    text = "Leo nimeuza maziwa 10, kila moja shilingi 60."
    parsed = parser.parse_transaction(text)

    assert parsed["success"] is True
    assert parsed["language"] == "sw"
    assert parsed["matched_sku"] == "PROD-MILK"
    assert parsed["quantity"] == 10
    assert parsed["unit_price"] == 60.0
    assert parsed["unit_cost"] == 50.0  # From catalogue
    assert parsed["total_revenue"] == 600.0
    assert parsed["cogs"] == 500.0
    assert parsed["projected_gross_profit"] == 100.0
    assert parsed["can_confirm"] is True
    assert len(parsed["validation_errors"]) == 0


def test_parse_english_bread_sale(parser):
    text = "Sold 5 loaves of white bread at 65 shillings each"
    parsed = parser.parse_transaction(text)

    assert parsed["success"] is True
    assert parsed["matched_sku"] == "PROD-BREAD"
    assert parsed["quantity"] == 5
    assert parsed["unit_price"] == 65.0
    assert parsed["total_revenue"] == 325.0
    assert parsed["can_confirm"] is True


def test_reject_overselling_past_available_stock(store, parser):
    # Milk has initial stock of 14 units
    text = "Leo nimeuza maziwa 50, kila moja shilingi 60."
    parsed = parser.parse_transaction(text)

    assert parsed["can_confirm"] is False
    assert len(parsed["validation_errors"]) > 0
    assert "Stock haitoshi" in parsed["validation_errors"][0]


def test_record_sale_updates_records_and_stock(store):
    initial_milk = store.get_product_by_sku("PROD-MILK")
    initial_stock = initial_milk["current_stock"]
    initial_tx_count = len(store.get_transactions())

    # Record 10 units of milk
    new_tx = store.record_sale(
        product_sku="PROD-MILK",
        quantity=10,
        unit_price=60.0,
        notes="Test sale"
    )

    assert new_tx["total_revenue"] == 600.0
    assert new_tx["gross_profit"] == 100.0

    # Stock must be decremented
    updated_milk = store.get_product_by_sku("PROD-MILK")
    assert updated_milk["current_stock"] == initial_stock - 10

    # Transaction list must grow
    assert len(store.get_transactions()) == initial_tx_count + 1


def test_reject_negative_or_zero_quantity(store):
    with pytest.raises(ValueError):
        store.record_sale(product_sku="PROD-MILK", quantity=-5, unit_price=60.0)

    with pytest.raises(ValueError):
        store.record_sale(product_sku="PROD-MILK", quantity=0, unit_price=60.0)
