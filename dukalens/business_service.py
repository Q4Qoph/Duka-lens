"""
Authoritative business logic and financial calculation engine for DukaLens AI.
All numbers and aggregations are strictly deterministic and testable.
"""
from collections import defaultdict
from datetime import datetime, timedelta
from typing import Dict, Any, List, Optional

from dukalens.data_store import DataStore


def calculate_kpis(store: DataStore, target_date: Optional[str] = None) -> Dict[str, Any]:
    """
    Computes primary business health metrics:
    - Today's revenue, COGS, gross profit, recorded expenses, net profit after expenses.
    - Weekly sales target progress.
    - Inventory valuation and stock alerts.
    """
    demo_date = store.metadata.get("demo_date", "2026-11-27")
    date_str = target_date or demo_date

    # Parse date to compute 7-day trailing window
    dt = datetime.strptime(date_str, "%Y-%m-%d")
    week_start_str = (dt - timedelta(days=6)).strftime("%Y-%m-%d")

    # 1. Today's metrics
    today_txs = store.get_transactions(start_date=date_str, end_date=date_str)
    today_revenue = round(sum(t["total_revenue"] for t in today_txs), 2)
    today_cogs = round(sum(t["cogs"] for t in today_txs), 2)
    today_gross_profit = round(today_revenue - today_cogs, 2)

    today_exps = store.get_expenses(start_date=date_str, end_date=date_str)
    today_expenses = round(sum(e["amount"] for e in today_exps), 2)
    today_net_profit = round(today_gross_profit - today_expenses, 2)

    # 2. 7-day Weekly window metrics
    week_txs = store.get_transactions(start_date=week_start_str, end_date=date_str)
    week_revenue = round(sum(t["total_revenue"] for t in week_txs), 2)
    week_cogs = round(sum(t["cogs"] for t in week_txs), 2)
    week_gross_profit = round(week_revenue - week_cogs, 2)

    week_exps = store.get_expenses(start_date=week_start_str, end_date=date_str)
    week_expenses = round(sum(e["amount"] for e in week_exps), 2)
    week_net_profit = round(week_gross_profit - week_expenses, 2)

    profile = store.get_profile()
    weekly_target = profile.get("weekly_target", 75000.0)
    target_progress_pct = round((week_revenue / weekly_target) * 100, 1) if weekly_target > 0 else 0.0

    # 3. Inventory metrics
    products = store.get_products()
    low_stock = [p for p in products if p["current_stock"] <= p["reorder_threshold"]]
    out_of_stock = [p for p in products if p["current_stock"] == 0]
    total_stock_value = round(sum(p["current_stock"] * p["cost_price"] for p in products), 2)
    total_retail_value = round(sum(p["current_stock"] * p["selling_price"] for p in products), 2)

    return {
        "date": date_str,
        "today_revenue": today_revenue,
        "today_cogs": today_cogs,
        "today_gross_profit": today_gross_profit,
        "today_expenses": today_expenses,
        "today_net_profit_after_expenses": today_net_profit,
        "today_tx_count": len(today_txs),
        "week_start": week_start_str,
        "week_end": date_str,
        "week_revenue": week_revenue,
        "week_cogs": week_cogs,
        "week_gross_profit": week_gross_profit,
        "week_expenses": week_expenses,
        "week_net_profit_after_expenses": week_net_profit,
        "weekly_target": weekly_target,
        "target_progress_pct": target_progress_pct,
        "target_shortfall": round(max(0.0, weekly_target - week_revenue), 2),
        "total_products": len(products),
        "low_stock_count": len(low_stock),
        "out_of_stock_count": len(out_of_stock),
        "total_stock_cost_value": total_stock_value,
        "total_stock_retail_value": total_retail_value,
    }


def get_sales_trends(store: DataStore, days: int = 14) -> List[Dict[str, Any]]:
    """Generates daily aggregated sales and profit history."""
    demo_date = store.metadata.get("demo_date", "2026-11-27")
    dt = datetime.strptime(demo_date, "%Y-%m-%d")
    start_date = (dt - timedelta(days=days - 1)).strftime("%Y-%m-%d")

    all_txs = store.get_transactions(start_date=start_date, end_date=demo_date)
    daily_map = defaultdict(lambda: {"revenue": 0.0, "cogs": 0.0, "gross_profit": 0.0, "tx_count": 0})

    for t in all_txs:
        d = t["date"]
        daily_map[d]["revenue"] += t["total_revenue"]
        daily_map[d]["cogs"] += t["cogs"]
        daily_map[d]["gross_profit"] += t["gross_profit"]
        daily_map[d]["tx_count"] += 1

    trend = []
    for i in range(days):
        day_str = (dt - timedelta(days=days - 1 - i)).strftime("%Y-%m-%d")
        data = daily_map[day_str]
        trend.append({
            "date": day_str,
            "revenue": round(data["revenue"], 2),
            "cogs": round(data["cogs"], 2),
            "gross_profit": round(data["gross_profit"], 2),
            "tx_count": data["tx_count"]
        })

    return trend


def get_top_selling_products(
    store: DataStore,
    start_date: Optional[str] = None,
    end_date: Optional[str] = None,
    limit: int = 5
) -> List[Dict[str, Any]]:
    """Identifies top products by revenue and quantity sold."""
    txs = store.get_transactions(start_date=start_date, end_date=end_date)
    grouped = defaultdict(lambda: {"quantity": 0, "revenue": 0.0, "gross_profit": 0.0, "name": ""})

    for t in txs:
        sku = t["product_sku"]
        grouped[sku]["name"] = t["product_name"]
        grouped[sku]["quantity"] += t["quantity"]
        grouped[sku]["revenue"] += t["total_revenue"]
        grouped[sku]["gross_profit"] += t["gross_profit"]

    sorted_prods = sorted(grouped.items(), key=lambda item: item[1]["revenue"], reverse=True)

    result = []
    for sku, val in sorted_prods[:limit]:
        rev = round(val["revenue"], 2)
        gp = round(val["gross_profit"], 2)
        margin = round((gp / rev * 100), 1) if rev > 0 else 0.0
        result.append({
            "sku": sku,
            "product_name": val["name"],
            "units_sold": val["quantity"],
            "revenue": rev,
            "gross_profit": gp,
            "margin_percentage": margin
        })

    return result


def get_restock_recommendations(store: DataStore) -> List[Dict[str, Any]]:
    """
    Transparent, deterministic restocking recommendations based on:
    - Current available stock vs reorder threshold.
    - 7-day average daily sales velocity.
    - Estimated days of runway before stockout.
    """
    demo_date = store.metadata.get("demo_date", "2026-11-27")
    dt = datetime.strptime(demo_date, "%Y-%m-%d")
    week_start = (dt - timedelta(days=6)).strftime("%Y-%m-%d")

    week_txs = store.get_transactions(start_date=week_start, end_date=demo_date)
    sales_velocity = defaultdict(int)
    for t in week_txs:
        sales_velocity[t["product_sku"]] += t["quantity"]

    recommendations = []
    for prod in store.get_products():
        sku = prod["sku"]
        units_sold_week = sales_velocity[sku]
        avg_daily_sales = round(units_sold_week / 7.0, 2)
        current_stock = prod["current_stock"]
        threshold = prod["reorder_threshold"]

        # Run rate calculation
        effective_rate = max(avg_daily_sales, 0.2)
        days_runway = round(current_stock / effective_rate, 1)

        needs_restock = False
        urgency = "NORMAL"

        if current_stock == 0:
            needs_restock = True
            urgency = "CRITICAL - OUT OF STOCK"
        elif current_stock <= threshold or days_runway <= 3.0:
            needs_restock = True
            urgency = "HIGH - REORDER NEEDED" if current_stock <= threshold else "MEDIUM - STOCK DEPLETING"

        if needs_restock:
            # Reorder enough for 7-10 days of runway plus buffer
            suggested_reorder = max(threshold * 2 - current_stock, int(avg_daily_sales * 7) + 5)
            estimated_cost = round(suggested_reorder * prod["cost_price"], 2)

            recommendations.append({
                "sku": sku,
                "product_name": prod["name"],
                "category": prod["category"],
                "current_stock": current_stock,
                "reorder_threshold": threshold,
                "unit": prod["unit"],
                "cost_price": prod["cost_price"],
                "avg_daily_sales": avg_daily_sales,
                "estimated_days_runway": days_runway,
                "urgency": urgency,
                "suggested_reorder_units": suggested_reorder,
                "estimated_restock_cost": estimated_cost,
                "reasoning": (
                    f"Current stock ({current_stock} {prod['unit']}) is at or below threshold ({threshold}). "
                    f"At {avg_daily_sales} units/day, stock will deplete in ~{days_runway} days."
                )
            })

    # Sort by lowest days runway
    recommendations.sort(key=lambda x: (x["current_stock"], x["estimated_days_runway"]))
    return recommendations
