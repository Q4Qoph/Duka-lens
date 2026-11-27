"""
Natural Language Transaction Parser for DukaLens AI.
Extracts structured sales entries from English and Kiswahili statements.
Combines Gemini structured extraction with robust deterministic fallback parsing.
"""
import json
import os
import re
from datetime import datetime
from typing import Dict, Any, Optional, List

from dukalens.config import GEMINI_API_KEY, GEMINI_MODEL
from dukalens.data_store import DataStore
from dukalens.schemas import TransactionExtraction


class TransactionParser:
    def __init__(self, data_store: DataStore):
        self.store = data_store
        self.api_key = os.getenv("GEMINI_API_KEY", GEMINI_API_KEY)
        self.client = None
        if self.api_key:
            try:
                from google import genai
                self.client = genai.Client(api_key=self.api_key)
            except Exception:
                self.client = None

    def parse_transaction(self, text: str) -> Dict[str, Any]:
        """
        Parses an unstructured English or Kiswahili statement into a structured sale candidate.
        Checks catalogue matching, stock availability, and computes projected gross profit.
        """
        if not text or not text.strip():
            return {
                "success": False,
                "error": "Tafadhali ingiza maelezo ya mauzo (Please enter transaction details)."
            }

        extracted = None
        if self.client:
            try:
                extracted = self._extract_with_gemini(text)
            except Exception as e:
                # Graceful fallback to regex pattern matching
                extracted = self._extract_with_rules(text)
        else:
            extracted = self._extract_with_rules(text)

        # Match against store catalogue
        product = None
        if extracted.get("product_name"):
            product = self.store.find_product_by_name(extracted["product_name"])

        matched_sku = product["sku"] if product else None
        official_name = product["name"] if product else extracted.get("product_name", "Unknown Product")

        # Validate fields
        missing_fields = []
        qty = extracted.get("quantity")
        price = extracted.get("unit_price")

        if qty is None or qty <= 0:
            missing_fields.append("quantity")

        if price is None or price <= 0:
            if product:
                price = product["selling_price"]  # Default to catalogue selling price
            else:
                missing_fields.append("unit_price")

        # Stock check
        validation_errors = []
        remaining_stock = None
        current_stock = None
        unit_cost = product["cost_price"] if product else 0.0

        if product:
            current_stock = product["current_stock"]
            if qty is not None and qty > 0:
                if current_stock < qty:
                    validation_errors.append(
                        f"Stock haitoshi! Kuna {current_stock} {product['unit']} pekee dukani, "
                        f"lakini unajaribu kuuza {qty}."
                    )
                else:
                    remaining_stock = current_stock - qty

        total_rev = round(qty * price, 2) if qty and price else 0.0
        cogs = round(qty * unit_cost, 2) if qty and unit_cost else 0.0
        projected_gp = round(total_rev - cogs, 2) if total_rev and cogs else 0.0

        is_valid = bool(product and not missing_fields and not validation_errors and qty and qty > 0 and price and price > 0)

        return {
            "success": True,
            "raw_text": text,
            "language": extracted.get("language", "en"),
            "transaction_type": "sale",
            "product_name": official_name,
            "matched_sku": matched_sku,
            "unit": product["unit"] if product else "unit",
            "quantity": qty,
            "unit_price": price,
            "unit_cost": unit_cost,
            "total_revenue": total_rev,
            "cogs": cogs,
            "projected_gross_profit": projected_gp,
            "current_stock": current_stock,
            "remaining_stock": remaining_stock,
            "missing_fields": missing_fields,
            "validation_errors": validation_errors,
            "is_valid": is_valid,
            "can_confirm": is_valid
        }

    def _extract_with_gemini(self, text: str) -> Dict[str, Any]:
        """Calls Gemini to parse transaction with structured schema."""
        prompt = f"""You are a transaction extraction assistant for a Kenyan retail shop.
Parse the following sales statement into JSON:
"{text}"

Identify:
- product_name (e.g. "maziwa", "fresh milk", "bread", "mayai")
- quantity (integer count sold)
- unit_price (selling price per individual unit in KES)
- language ("sw" for Kiswahili, "en" for English)

Respond ONLY with valid JSON with keys: product_name (string), quantity (int or null), unit_price (float or null), language (string)."""

        response = self.client.models.generate_content(
            model=GEMINI_MODEL,
            contents=prompt,
        )
        raw_resp = response.text.strip()
        # Clean potential markdown fences
        if raw_resp.startswith("```"):
            lines = raw_resp.split("\n")
            if lines[0].startswith("```"):
                lines = lines[1:]
            if lines and lines[-1].startswith("```"):
                lines = lines[:-1]
            raw_resp = "\n".join(lines).strip()

        return json.loads(raw_resp)

    def _extract_with_rules(self, text: str) -> Dict[str, Any]:
        """
        High-accuracy rule-based regex extractor for Kenyan retail phrases.
        Examples:
        - 'Leo nimeuza maziwa 10, kila moja shilingi 60'
        - 'Nimeuza mayai 12 kwa shilingi 20 kila moja'
        - 'Sold 5 loaves of bread at 65'
        - 'Sold 3 milk at 60 bob'
        """
        lower = text.lower().strip()
        is_swahili = any(w in lower for w in ["nimeuza", "leo", "kila", "moja", "shilingi", "bei", "dukani", "mayai", "maziwa", "mkate", "sukari", "unga"])

        # 1. Product detection
        found_product = None
        for p in self.store.get_products():
            if p["name"].lower() in lower:
                found_product = p["name"]
                break
            for a in p.get("aliases", []):
                # match as word boundary
                pattern = r'\b' + re.escape(a.lower()) + r'\b'
                if re.search(pattern, lower):
                    found_product = p["name"]
                    break
            if found_product:
                break

        # 2. Quantity detection
        # Look for patterns like: "10 maziwa", "maziwa 10", "sold 5 loaves", "mayai 12"
        quantity = None
        qty_matches = re.findall(r'\b(\d+)\s*(?:pack|packet|loaves|loaf|bottle|bottles|tray|trays|piece|pieces|head|heads|kg|bunch|bunches|unit|units)?\b', lower)

        # Numbers associated with prices vs quantities
        # Price indicators: "shilingi 60", "60 bob", "at 65", "kwa 60", "sh 60", "kes 60"
        price = None
        price_match = re.search(r'(?:shilingi|sh|kes|bob|kwa|at|@)\s*(\d+(?:\.\d+)?)', lower)
        if not price_match:
            price_match = re.search(r'(\d+(?:\.\d+)?)\s*(?:bob|shilingi|sh|kes)', lower)

        if price_match:
            price = float(price_match.group(1))

        # Filter out price number from quantity candidates
        for qm in qty_matches:
            val = int(qm)
            if price and abs(val - price) < 0.001:
                continue
            quantity = val
            break

        # If quantity wasn't found before, look for word numbers
        word_numbers = {
            "moja": 1, "mbili": 2, "tatu": 3, "nne": 4, "tano": 5,
            "sita": 6, "saba": 7, "nane": 8, "tisa": 9, "kumi": 10,
            "one": 1, "two": 2, "three": 3, "four": 4, "five": 5,
            "six": 6, "seven": 7, "eight": 8, "nine": 9, "ten": 10,
            "dozen": 12, "dazeni": 12
        }
        if quantity is None:
            for word, num in word_numbers.items():
                if re.search(r'\b' + word + r'\b', lower):
                    quantity = num
                    break

        return {
            "product_name": found_product,
            "quantity": quantity,
            "unit_price": price,
            "language": "sw" if is_swahili else "en"
        }
