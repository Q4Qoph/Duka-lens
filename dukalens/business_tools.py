"""
Authoritative Python business tools for Google ADK Agent.
Registered with docstrings, strict type annotations, and structured return dicts.
Grounds the agent in session-isolated retail records.
"""
from typing import Dict, Any, List, Optional
from datetime import datetime

from dukalens.data_store import DataStore
from dukalens.business_service import (
    calculate_kpis,
    get_sales_trends,
    get_top_selling_products,
    get_restock_recommendations as compute_restock_recommendations
)


class DukaLensTools:
    """Encapsulates business tools bound to a specific session DataStore."""

    def __init__(self, data_store: DataStore):
        self.store = data_store

    def get_business_profile(self) -> Dict[str, Any]:
        """Returns the business profile, location, owner, currency, and weekly sales target.
        
        Returns:
            dict containing business name, owner, location, currency, and weekly target.
        """
        profile = self.store.get_profile()
        return {
            "status": "success",
            "tool": "get_business_profile",
            "data": profile
        }

    def get_inventory(self) -> Dict[str, Any]:
        """Retrieves the complete product inventory catalogue with stock levels and prices.
        
        Returns:
            dict containing list of all products, current stock, buying price, and selling price.
        """
        products = self.store.get_products()
        return {
            "status": "success",
            "tool": "get_inventory",
            "product_count": len(products),
            "data": products
        }

    def get_product_details(self, product_name: str) -> Dict[str, Any]:
        """Looks up specific product information by product name or common alias (e.g. 'maziwa', 'milk', 'mkate').
        
        Args:
            product_name: The name or alias of the product to query.
            
        Returns:
            dict containing product SKU, cost price, selling price, current stock, and threshold.
        """
        prod = self.store.find_product_by_name(product_name)
        if not prod:
            return {
                "status": "not_found",
                "tool": "get_product_details",
                "message": f"Product '{product_name}' was not found in the catalogue."
            }
        return {
            "status": "success",
            "tool": "get_product_details",
            "data": prod
        }

    def get_sales_summary(self, start_date: str = "", end_date: str = "") -> Dict[str, Any]:
        """Returns aggregate sales revenue and transaction count for a specified date range (YYYY-MM-DD).
        If dates are omitted, defaults to today's sales.
        
        Args:
            start_date: Optional start date in YYYY-MM-DD format.
            end_date: Optional end date in YYYY-MM-DD format.
        """
        demo_date = self.store.metadata.get("demo_date", "2026-11-27")
        s_date = start_date or demo_date
        e_date = end_date or demo_date

        txs = self.store.get_transactions(start_date=s_date, end_date=e_date)
        total_rev = round(sum(t["total_revenue"] for t in txs), 2)
        total_cogs = round(sum(t["cogs"] for t in txs), 2)
        total_gp = round(total_rev - total_cogs, 2)

        return {
            "status": "success",
            "tool": "get_sales_summary",
            "date_range": {"start_date": s_date, "end_date": e_date},
            "data": {
                "transaction_count": len(txs),
                "total_revenue_kes": total_rev,
                "cost_of_goods_sold_kes": total_cogs,
                "gross_profit_kes": total_gp
            }
        }

    def get_profit_summary(self, start_date: str = "", end_date: str = "") -> Dict[str, Any]:
        """Provides authoritative profit analysis: gross profit, operating expenses, and net profit after recorded expenses.
        
        Args:
            start_date: Optional start date (YYYY-MM-DD).
            end_date: Optional end date (YYYY-MM-DD).
        """
        demo_date = self.store.metadata.get("demo_date", "2026-11-27")
        s_date = start_date or demo_date
        e_date = end_date or demo_date

        txs = self.store.get_transactions(start_date=s_date, end_date=e_date)
        exps = self.store.get_expenses(start_date=s_date, end_date=e_date)

        rev = round(sum(t["total_revenue"] for t in txs), 2)
        cogs = round(sum(t["cogs"] for t in txs), 2)
        gross_profit = round(rev - cogs, 2)
        expenses_total = round(sum(e["amount"] for e in exps), 2)
        net_profit_after_expenses = round(gross_profit - expenses_total, 2)

        return {
            "status": "success",
            "tool": "get_profit_summary",
            "date_range": {"start_date": s_date, "end_date": e_date},
            "data": {
                "revenue_kes": rev,
                "cogs_kes": cogs,
                "gross_profit_kes": gross_profit,
                "recorded_operating_expenses_kes": expenses_total,
                "net_profit_after_recorded_expenses_kes": net_profit_after_expenses,
                "gross_profit_margin_pct": round((gross_profit / rev * 100), 1) if rev > 0 else 0.0,
                "operating_expense_breakdown": [
                    {"category": e["category"], "amount": e["amount"], "description": e["description"]}
                    for e in exps
                ]
            }
        }

    def get_low_stock_products(self) -> Dict[str, Any]:
        """Identifies all products currently at or below their reorder threshold or completely out of stock.
        
        Returns:
            dict containing list of products with low stock, current quantity, and threshold.
        """
        products = self.store.get_products()
        low_stock = [
            {
                "sku": p["sku"],
                "name": p["name"],
                "current_stock": p["current_stock"],
                "reorder_threshold": p["reorder_threshold"],
                "unit": p["unit"],
                "status": "OUT_OF_STOCK" if p["current_stock"] == 0 else "LOW_STOCK"
            }
            for p in products if p["current_stock"] <= p["reorder_threshold"]
        ]

        return {
            "status": "success",
            "tool": "get_low_stock_products",
            "count": len(low_stock),
            "data": low_stock
        }

    def get_best_selling_products(
        self, start_date: str = "", end_date: str = "", limit: int = 5
    ) -> Dict[str, Any]:
        """Returns the highest revenue and highest volume selling products for the given date range.
        
        Args:
            start_date: Optional start date (YYYY-MM-DD).
            end_date: Optional end date (YYYY-MM-DD).
            limit: Maximum number of products to return (default 5).
        """
        top_prods = get_top_selling_products(
            self.store, start_date=start_date or None, end_date=end_date or None, limit=limit
        )
        return {
            "status": "success",
            "tool": "get_best_selling_products",
            "data": top_prods
        }

    def get_sales_trend(self, start_date: str = "", end_date: str = "") -> Dict[str, Any]:
        """Returns the daily sales and gross profit trend over the last 14 days.
        
        Args:
            start_date: Optional start date.
            end_date: Optional end date.
        """
        trends = get_sales_trends(self.store, days=14)
        return {
            "status": "success",
            "tool": "get_sales_trend",
            "data": trends
        }

    def get_target_progress(self) -> Dict[str, Any]:
        """Evaluates progress towards the weekly revenue target (KES 75,000) over the trailing 7 days.
        
        Returns:
            dict containing current weekly revenue, target amount, progress percentage, and shortfall.
        """
        kpis = calculate_kpis(self.store)
        return {
            "status": "success",
            "tool": "get_target_progress",
            "data": {
                "period": f"{kpis['week_start']} to {kpis['week_end']}",
                "weekly_target_kes": kpis["weekly_target"],
                "week_revenue_kes": kpis["week_revenue"],
                "target_progress_percentage": kpis["target_progress_pct"],
                "target_shortfall_kes": kpis["target_shortfall"],
                "status": "ACHIEVED" if kpis["target_progress_pct"] >= 100 else "IN_PROGRESS"
            }
        }

    def get_restock_recommendations(self) -> Dict[str, Any]:
        """Generates transparent restocking recommendations with suggested order quantities and runway calculations.
        
        Returns:
            dict containing products needing restock, estimated cost, runway days, and reasoning.
        """
        recs = compute_restock_recommendations(self.store)
        total_restock_cost = round(sum(r["estimated_restock_cost"] for r in recs), 2)
        return {
            "status": "success",
            "tool": "get_restock_recommendations",
            "count": len(recs),
            "estimated_total_capital_needed_kes": total_restock_cost,
            "data": recs
        }
