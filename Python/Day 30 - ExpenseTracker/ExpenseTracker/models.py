"""Data model for an expense."""
from dataclasses import dataclass
from datetime import date

ALLOWED_PAYMENT_METHODS = {"Cash", "UPI", "Card", "Bank Transfer"}

@dataclass
class Expense:
    expense_id: int
    title: str
    amount: float
    category: str
    expense_date: date
    payment_method: str

    def __post_init__(self) -> None:
        if self.expense_id <= 0:
            raise ValueError("Expense ID must be positive.")
        if not self.title.strip():
            raise ValueError("Title cannot be empty.")
        if self.amount <= 0:
            raise ValueError("Amount must be greater than zero.")
        if not self.category.strip():
            raise ValueError("Category cannot be empty.")
        if self.payment_method not in ALLOWED_PAYMENT_METHODS:
            raise ValueError("Unsupported payment method.")
