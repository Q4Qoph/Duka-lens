"""
Unit tests for multi-session isolation and data safety.
Ensures mutations in one session never leak into other sessions or mutate seed file.
"""
import pytest
from dukalens.data_store import DataStore


def test_session_data_stores_are_isolated():
    store_a = DataStore()
    store_b = DataStore()

    initial_stock_a = store_a.get_product_by_sku("PROD-MILK")["current_stock"]
    initial_stock_b = store_b.get_product_by_sku("PROD-MILK")["current_stock"]
    assert initial_stock_a == initial_stock_b

    # Mutate store A by selling 10 milk
    store_a.record_sale("PROD-MILK", 10, 60.0)

    # Store A stock must be decremented
    assert store_a.get_product_by_sku("PROD-MILK")["current_stock"] == initial_stock_a - 10

    # Store B stock MUST remain unchanged
    assert store_b.get_product_by_sku("PROD-MILK")["current_stock"] == initial_stock_b


def test_reset_returns_store_to_pristine_baseline():
    store = DataStore()
    initial_stock = store.get_product_by_sku("PROD-MILK")["current_stock"]
    initial_tx_count = len(store.get_transactions())

    # Perform mutations
    store.record_sale("PROD-MILK", 5, 60.0)
    assert store.get_product_by_sku("PROD-MILK")["current_stock"] == initial_stock - 5
    assert len(store.get_transactions()) == initial_tx_count + 1

    # Reset
    store.reset()

    # Verify baseline restored
    assert store.get_product_by_sku("PROD-MILK")["current_stock"] == initial_stock
    assert len(store.get_transactions()) == initial_tx_count
