"""
Generates synthetic dataset for Mwangaza Duka (Mombasa, Kenya).
14 days of historical transactions up to current date.
"""
import json
import random
from datetime import datetime, timedelta
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
OUTPUT_FILE = BASE_DIR / "data" / "business.json"

PRODUCTS = [
    {
        "sku": "PROD-MILK",
        "name": "Fresh Milk 500ml",
        "category": "Dairy & Refrigerated",
        "unit": "packet",
        "cost_price": 50.0,
        "selling_price": 60.0,
        "current_stock": 14,
        "reorder_threshold": 15,
        "aliases": ["maziwa", "milk", "fresh milk", "maziwa fresh", "packet of milk"]
    },
    {
        "sku": "PROD-BREAD",
        "name": "White Bread 400g",
        "category": "Bakery",
        "unit": "loaf",
        "cost_price": 55.0,
        "selling_price": 65.0,
        "current_stock": 25,
        "reorder_threshold": 10,
        "aliases": ["mkate", "bread", "white bread", "boflo"]
    },
    {
        "sku": "PROD-SUGAR",
        "name": "Sugar 1kg",
        "category": "Pantry & Staples",
        "unit": "kg",
        "cost_price": 130.0,
        "selling_price": 160.0,
        "current_stock": 18,
        "reorder_threshold": 10,
        "aliases": ["sukari", "sugar", "sukari 1kg"]
    },
    {
        "sku": "PROD-RICE",
        "name": "Daawat Basmati Rice 1kg",
        "category": "Pantry & Staples",
        "unit": "kg",
        "cost_price": 210.0,
        "selling_price": 260.0,
        "current_stock": 20,
        "reorder_threshold": 8,
        "aliases": ["mchele", "rice", "basmati rice", "daawat"]
    },
    {
        "sku": "PROD-UNGA",
        "name": "Pembe Maize Flour 2kg",
        "category": "Pantry & Staples",
        "unit": "bale_packet",
        "cost_price": 120.0,
        "selling_price": 150.0,
        "current_stock": 22,
        "reorder_threshold": 12,
        "aliases": ["unga", "pembe", "unga wa ugali", "maize flour"]
    },
    {
        "sku": "PROD-OIL",
        "name": "Rina Cooking Oil 1L",
        "category": "Pantry & Staples",
        "unit": "bottle",
        "cost_price": 240.0,
        "selling_price": 290.0,
        "current_stock": 4,
        "reorder_threshold": 8,
        "aliases": ["mafuta", "cooking oil", "rina", "oil", "mafuta ya kupikia"]
    },
    {
        "sku": "PROD-EGGS",
        "name": "Fresh Farm Eggs (Unit)",
        "category": "Poultry & Dairy",
        "unit": "egg",
        "cost_price": 14.0,
        "selling_price": 20.0,
        "current_stock": 45,
        "reorder_threshold": 20,
        "aliases": ["mayai", "eggs", "yai", "egg"]
    },
    {
        "sku": "PROD-TOMATO",
        "name": "Red Tomatoes 1kg",
        "category": "Fresh Produce",
        "unit": "kg",
        "cost_price": 70.0,
        "selling_price": 100.0,
        "current_stock": 15,
        "reorder_threshold": 10,
        "aliases": ["nyanya", "tomatoes", "tomato"]
    },
    {
        "sku": "PROD-ONION",
        "name": "Red Onions 1kg",
        "category": "Fresh Produce",
        "unit": "kg",
        "cost_price": 80.0,
        "selling_price": 110.0,
        "current_stock": 16,
        "reorder_threshold": 10,
        "aliases": ["vitunguu", "onions", "onion", "kitunguu"]
    },
    {
        "sku": "PROD-POTATO",
        "name": "Shangi Potatoes 2kg",
        "category": "Fresh Produce",
        "unit": "pack",
        "cost_price": 110.0,
        "selling_price": 150.0,
        "current_stock": 12,
        "reorder_threshold": 8,
        "aliases": ["viazi", "potatoes", "potato", "shangi"]
    },
    {
        "sku": "PROD-BEANS",
        "name": "Yellow Beans 1kg",
        "category": "Pantry & Staples",
        "unit": "kg",
        "cost_price": 130.0,
        "selling_price": 170.0,
        "current_stock": 15,
        "reorder_threshold": 8,
        "aliases": ["maharagwe", "beans", "yellow beans", "maharage"]
    },
    {
        "sku": "PROD-TEA",
        "name": "Ketepa Chai Tea 100g",
        "category": "Beverages",
        "unit": "packet",
        "cost_price": 45.0,
        "selling_price": 60.0,
        "current_stock": 30,
        "reorder_threshold": 12,
        "aliases": ["majani", "tea leaves", "ketepa", "chai"]
    },
    {
        "sku": "PROD-SOAP",
        "name": "Menengai Bar Soap 1kg",
        "category": "Household & Hygiene",
        "unit": "bar",
        "cost_price": 135.0,
        "selling_price": 175.0,
        "current_stock": 14,
        "reorder_threshold": 8,
        "aliases": ["sabuni", "soap", "menengai", "bar soap"]
    },
    {
        "sku": "PROD-WATER",
        "name": "Dasani Bottled Water 500ml",
        "category": "Beverages",
        "unit": "bottle",
        "cost_price": 25.0,
        "selling_price": 40.0,
        "current_stock": 36,
        "reorder_threshold": 15,
        "aliases": ["maji", "water", "dasani", "bottled water"]
    },
    {
        "sku": "PROD-MANDAZI",
        "name": "Fresh Mandazi",
        "category": "Bakery",
        "unit": "piece",
        "cost_price": 10.0,
        "selling_price": 20.0,
        "current_stock": 8,
        "reorder_threshold": 15,
        "aliases": ["mandazi", "mahamri", "swahili bun"]
    },
    {
        "sku": "PROD-CABBAGE",
        "name": "Fresh Cabbage (Head)",
        "category": "Fresh Produce",
        "unit": "head",
        "cost_price": 40.0,
        "selling_price": 70.0,
        "current_stock": 12,
        "reorder_threshold": 8,
        "aliases": ["kabeji", "cabbage"]
    },
    {
        "sku": "PROD-SUKUMA",
        "name": "Sukuma Wiki (Bunch)",
        "category": "Fresh Produce",
        "unit": "bunch",
        "cost_price": 15.0,
        "selling_price": 30.0,
        "current_stock": 25,
        "reorder_threshold": 15,
        "aliases": ["sukuma", "sukuma wiki", "kales"]
    },
    {
        "sku": "PROD-ROYCO",
        "name": "Royco Mchuzi Mix 200g",
        "category": "Spices & Condiments",
        "unit": "container",
        "cost_price": 65.0,
        "selling_price": 85.0,
        "current_stock": 20,
        "reorder_threshold": 10,
        "aliases": ["royco", "mchuzi mix"]
    }
]

def generate_dataset():
    random.seed(42)  # Deterministic seed for reproducible testing
    today = datetime(2026, 11, 27)

    profile = {
        "name": "Mwangaza Duka",
        "owner": "Amina Mwangi",
        "location": "Kongowea Market, Nyali, Mombasa",
        "currency": "KES",
        "weekly_target": 75000.0,
        "operating_since": "2023-04-15",
        "phone": "+254 712 345 678",
        "description": "Retail kiosk and fresh produce grocery in Mombasa serving local residents and commuters."
    }

    # Generate 14 days of realistic sales transactions
    transactions = []
    tx_counter = 1001

    # Product weights for popularity
    popular_skus = ["PROD-MILK", "PROD-BREAD", "PROD-EGGS", "PROD-SUGAR", "PROD-UNGA", "PROD-WATER", "PROD-MANDAZI", "PROD-TOMATO"]

    for days_back in range(13, -1, -1):
        tx_date = today - timedelta(days=days_back)
        date_str = tx_date.strftime("%Y-%m-%d")

        # More transactions on recent days
        num_sales = random.randint(10, 16) if days_back > 0 else 6  # Today has 6 sales so far

        for _ in range(num_sales):
            hour = random.randint(7, 20)
            minute = random.randint(0, 59)
            time_str = f"{hour:02d}:{minute:02d}:00"

            if random.random() < 0.65:
                sku = random.choice(popular_skus)
            else:
                sku = random.choice([p["sku"] for p in PRODUCTS])

            prod = next(p for p in PRODUCTS if p["sku"] == sku)

            # Realistic quantities per transaction
            if prod["sku"] in ["PROD-EGGS", "PROD-MANDAZI"]:
                qty = random.randint(2, 6)
            elif prod["sku"] in ["PROD-MILK", "PROD-BREAD"]:
                qty = random.randint(1, 3)
            elif prod["sku"] in ["PROD-OIL", "PROD-UNGA", "PROD-RICE"]:
                qty = random.randint(1, 2)
            else:
                qty = random.randint(1, 2)

            unit_price = prod["selling_price"]
            unit_cost = prod["cost_price"]
            rev = round(qty * unit_price, 2)
            cogs = round(qty * unit_cost, 2)
            gp = round(rev - cogs, 2)

            transactions.append({
                "id": f"TX-{tx_counter}",
                "date": date_str,
                "time": time_str,
                "product_sku": prod["sku"],
                "product_name": prod["name"],
                "quantity": qty,
                "unit_price": unit_price,
                "unit_cost": unit_cost,
                "total_revenue": rev,
                "cogs": cogs,
                "gross_profit": gp,
                "notes": "Walk-in cash/M-Pesa sale"
            })
            tx_counter += 1

    # Recorded Operating Expenses over the 14-day window
    expenses = [
        {
            "id": "EXP-101",
            "date": (today - timedelta(days=12)).strftime("%Y-%m-%d"),
            "category": "Utilities",
            "description": "Kenya Power Electricity Token for cooler & lights",
            "amount": 1200.0
        },
        {
            "id": "EXP-102",
            "date": (today - timedelta(days=9)).strftime("%Y-%m-%d"),
            "category": "Transport",
            "description": "Tuk-tuk cargo transport from Marikiti Wholesale Market",
            "amount": 800.0
        },
        {
            "id": "EXP-103",
            "date": (today - timedelta(days=6)).strftime("%Y-%m-%d"),
            "category": "Licensing",
            "description": "County Government of Mombasa daily market cess & sanitation fee",
            "amount": 500.0
        },
        {
            "id": "EXP-104",
            "date": (today - timedelta(days=3)).strftime("%Y-%m-%d"),
            "category": "Supplies",
            "description": "Packaging bags & brown paper wrapping packs",
            "amount": 450.0
        },
        {
            "id": "EXP-105",
            "date": (today - timedelta(days=1)).strftime("%Y-%m-%d"),
            "category": "Transport",
            "description": "Bodaboda fresh milk collection transport fee",
            "amount": 350.0
        }
    ]

    dataset = {
        "metadata": {
            "version": "1.0.0",
            "generated_at": datetime.now().isoformat(),
            "demo_date": today.strftime("%Y-%m-%d"),
            "is_synthetic": True,
            "disclaimer": "Synthetic retail dataset for Mwangaza Duka demonstration at Pre-DevFest Pwani 2026."
        },
        "business_profile": profile,
        "products": PRODUCTS,
        "transactions": transactions,
        "expenses": expenses
    }

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(dataset, f, indent=2, ensure_ascii=False)

    print(f"Generated {len(PRODUCTS)} products, {len(transactions)} transactions, {len(expenses)} expenses to {OUTPUT_FILE}")

if __name__ == "__main__":
    generate_dataset()
