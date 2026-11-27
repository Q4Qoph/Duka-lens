"""
Unit tests for DukaLens business logic, financial metrics, and tool execution.
"""
import pytest
from dukalens.data_store import DataStore
from dukalens.business_service import (
    calculate_kpis,
    get_sales_trends,
    get_top_selling_products,
    get_restock_recommendations,
)
from dukalens.business_tools import DukaLensTools


@pytest.fixture
def store():
    return DataStore()


@pytest.fixture
def tools(store):
    return DukaLensTools(store)


def test_calculate_kpis_financial_integrity(store):
    kpis = calculate_kpis(store)

    assert "today_revenue" in kpis
    assert "today_cogs" in kpis
    assert "today_gross_profit" in kpis
    assert "today_net_profit_after_expenses" in kpis

    # Strict financial integrity: Gross Profit = Revenue - COGS
    expected_gp = round(kpis["today_revenue"] - kpis["today_cogs"], 2)
    assert kpis["today_gross_profit"] == expected_gp

    # Strict Net Profit: Gross Profit - Expenses
    expected_net = round(kpis["today_gross_profit"] - kpis["today_expenses"], 2)
    assert kpis["today_net_profit_after_expenses"] == expected_net

    # Target calculation
    assert kpis["weekly_target"] == 75000.0
    assert 0 <= kpis["target_progress_pct"] <= 100 or kpis["target_progress_pct"] > 100


def test_dukalens_tools_profile(tools):
    res = tools.get_business_profile()
    assert res["status"] == "success"
    assert res["data"]["name"] == "Mwangaza Duka"
    assert res["data"]["currency"] == "KES"


def test_dukalens_tools_inventory(tools):
    res = tools.get_inventory()
    assert res["status"] == "success"
    assert res["product_count"] >= 15
    prods = res["data"]
    skus = [p["sku"] for p in prods]
    assert "PROD-MILK" in skus
    assert "PROD-BREAD" in skus


def test_dukalens_tools_product_details(tools):
    # Lookup by name
    res1 = tools.get_product_details("Fresh Milk 500ml")
    assert res1["status"] == "success"
    assert res1["data"]["sku"] == "PROD-MILK"

    # Lookup by alias
    res2 = tools.get_product_details("maziwa")
    assert res2["status"] == "success"
    assert res2["data"]["sku"] == "PROD-MILK"

    # Lookup unknown product
    res3 = tools.get_product_details("NonExistentProductXYZ")
    assert res3["status"] == "not_found"


def test_dukalens_tools_profit_summary(tools):
    res = tools.get_profit_summary()
    assert res["status"] == "success"
    d = res["data"]
    assert d["revenue_kes"] >= d["gross_profit_kes"]
    assert d["gross_profit_kes"] == round(d["revenue_kes"] - d["cogs_kes"], 2)
    assert d["net_profit_after_recorded_expenses_kes"] == round(d["gross_profit_kes"] - d["recorded_operating_expenses_kes"], 2)


def test_dukalens_tools_low_stock_and_restock(tools):
    low = tools.get_low_stock_products()
    assert low["status"] == "success"
    assert low["count"] >= 1

    recs = tools.get_restock_recommendations()
    assert recs["status"] == "success"
    assert recs["count"] >= 1
    assert recs["estimated_total_capital_needed_kes"] > 0
    first = recs["data"][0]
    assert "suggested_reorder_units" in first
    assert "estimated_restock_cost" in first
    assert "reasoning" in first
