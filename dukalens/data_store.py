"""
Session-isolated data store for DukaLens AI.
Loads synthetic seed data and maintains in-memory state per user session.
"""
import copy
import json
from datetime import datetime
from pathlib import Path
from typing import Dict, Any, List, Optional

from dukalens.config import DEFAULT_DATA_FILE
from dukalens.schemas import Product, Transaction, Expense, BusinessProfile


class DataStore:
    def __init__(self, data_file: Optional[Path] = None):
        self.data_file = data_file or DEFAULT_DATA_FILE
        self.profile: Dict[str, Any] = {}
        self.products: List[Dict[str, Any]] = []
        self.transactions: List[Dict[str, Any]] = []
        self.expenses: List[Dict[str, Any]] = []
        self.metadata: Dict[str, Any] = {}
        self.load_seed_data()

    def load_seed_data(self) -> None:
        """Loads or reloads the seed data from JSON."""
        if not self.data_file.exists():
            raise FileNotFoundError(f"Seed data not found at {self.data_file}")

        with open(self.data_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        self.metadata = copy.deepcopy(data.get("metadata", {}))
        self.profile = copy.deepcopy(data.get("business_profile", {}))
        self.products = copy.deepcopy(data.get("products", []))
        self.transactions = copy.deepcopy(data.get("transactions", []))
        self.expenses = copy.deepcopy(data.get("expenses", []))

    def reset(self) -> None:
        """Resets the store back to the clean seed baseline."""
        self.load_seed_data()

    def get_profile(self) -> Dict[str, Any]:
        return copy.deepcopy(self.profile)

    def get_products(self) -> List[Dict[str, Any]]:
        return copy.deepcopy(self.products)

    def get_product_by_sku(self, sku: str) -> Optional[Dict[str, Any]]:
        for prod in self.products:
            if prod["sku"].lower() == sku.lower():
                return copy.deepcopy(prod)
        return None

    def find_product_by_name(self, query: str) -> Optional[Dict[str, Any]]:
        """Searches product by name or alias case-insensitively."""
        if not query:
            return None
        q = query.strip().lower()

        # 1. Exact match on name or sku
        for prod in self.products:
            if prod["name"].lower() == q or prod["sku"].lower() == q:
                return copy.deepcopy(prod)

        # 2. Check aliases
        for prod in self.products:
            for alias in prod.get("aliases", []):
                if alias.lower() == q:
                    return copy.deepcopy(prod)

        # 3. Substring match
        for prod in self.products:
            if q in prod["name"].lower():
                return copy.deepcopy(prod)
            for alias in prod.get("aliases", []):
                if q in alias.lower() or alias.lower() in q:
                    return copy.deepcopy(prod)

        return None

    def get_transactions(
        self, start_date: Optional[str] = None, end_date: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        txs = self.transactions
        if start_date:
            txs = [t for t in txs if t["date"] >= start_date]
        if end_date:
            txs = [t for t in txs if t["date"] <= end_date]
        return copy.deepcopy(txs)

    def get_expenses(
        self, start_date: Optional[str] = None, end_date: Optional[str] = None
    ) -> List[Dict[str, Any]]:
        exps = self.expenses
        if start_date:
            exps = [e for e in exps if e["date"] >= start_date]
        if end_date:
            exps = [e for e in exps if e["date"] <= end_date]
        return copy.deepcopy(exps)

    def record_sale(
        self,
        product_sku: str,
        quantity: int,
        unit_price: float,
        notes: Optional[str] = None,
        date_str: Optional[str] = None
    ) -> Dict[str, Any]:
        """
        Deducts stock and records an authoritative sale.
        Validates quantity and available stock.
        """
        if quantity <= 0:
            raise ValueError(f"Quantity must be greater than zero. Received: {quantity}")

        # Find target product in mutable storage
        target_prod = None
        for prod in self.products:
            if prod["sku"].lower() == product_sku.lower():
                target_prod = prod
                break

        if not target_prod:
            raise ValueError(f"Product with SKU '{product_sku}' not found in catalogue.")

        if target_prod["current_stock"] < quantity:
            raise ValueError(
                f"Insufficient stock for '{target_prod['name']}'. "
                f"Requested: {quantity}, Available: {target_prod['current_stock']}"
            )

        # Update stock
        target_prod["current_stock"] -= quantity

        now = datetime.now()
        tx_date = date_str or self.metadata.get("demo_date", now.strftime("%Y-%m-%d"))
        tx_time = now.strftime("%H:%M:%S")

        tx_id = f"TX-{len(self.transactions) + 1001}"
        unit_cost = target_prod["cost_price"]
        total_rev = round(quantity * unit_price, 2)
        cogs = round(quantity * unit_cost, 2)
        gross_profit = round(total_rev - cogs, 2)

        new_tx = {
            "id": tx_id,
            "date": tx_date,
            "time": tx_time,
            "product_sku": target_prod["sku"],
            "product_name": target_prod["name"],
            "quantity": quantity,
            "unit_price": unit_price,
            "unit_cost": unit_cost,
            "total_revenue": total_rev,
            "cogs": cogs,
            "gross_profit": gross_profit,
            "notes": notes or "Recorded via DukaLens AI"
        }

        self.transactions.append(new_tx)
        return copy.deepcopy(new_tx)

    def restock_product(self, product_sku: str, quantity: int) -> Dict[str, Any]:
        """Replenishes stock for a product."""
        if quantity <= 0:
            raise ValueError("Restock quantity must be positive.")

        for prod in self.products:
            if prod["sku"].lower() == product_sku.lower():
                prod["current_stock"] += quantity
                return copy.deepcopy(prod)

        raise ValueError(f"Product SKU '{product_sku}' not found.")
