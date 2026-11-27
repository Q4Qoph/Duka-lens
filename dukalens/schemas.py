"""
Pydantic schemas for DukaLens AI
"""
from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field


class Product(BaseModel):
    sku: str
    name: str
    category: str
    unit: str
    cost_price: float
    selling_price: float
    current_stock: int
    reorder_threshold: int
    aliases: List[str] = Field(default_factory=list)


class Transaction(BaseModel):
    id: str
    date: str  # ISO YYYY-MM-DD
    time: str  # HH:MM:SS
    product_sku: str
    product_name: str
    quantity: int
    unit_price: float
    unit_cost: float
    total_revenue: float
    cogs: float
    gross_profit: float
    notes: Optional[str] = None


class Expense(BaseModel):
    id: str
    date: str
    category: str
    description: str
    amount: float


class BusinessProfile(BaseModel):
    name: str
    owner: str
    location: str
    currency: str = "KES"
    weekly_target: float
    operating_since: str
    phone: Optional[str] = None


class TransactionExtraction(BaseModel):
    """Structured extraction of a transaction from natural language"""
    transaction_type: str = Field(description="'sale' or 'expense'")
    product_name: Optional[str] = Field(None, description="Name of the product in the sale")
    matched_sku: Optional[str] = Field(None, description="Matched SKU in the catalogue if resolved")
    quantity: Optional[int] = Field(None, description="Quantity sold")
    unit_price: Optional[float] = Field(None, description="Selling price per unit in KES")
    transaction_date: Optional[str] = Field(None, description="Date of transaction (YYYY-MM-DD)")
    missing_fields: List[str] = Field(default_factory=list, description="Fields required but not stated")
    confidence: float = Field(default=1.0, description="Extraction confidence score 0.0-1.0")
    language: str = Field(default="en", description="'en' for English, 'sw' for Kiswahili")
    clarification_question: Optional[str] = Field(None, description="Question to ask user if information is missing")
