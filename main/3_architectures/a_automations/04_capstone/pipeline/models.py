"""
Capstone: Data Models
====================

Standardized models for the data we process in our pipeline.
"""

from pydantic import BaseModel, Field

class SalesRecord(BaseModel):
    """Represents a single row of sales data."""
    date: str
    product: str = Field(..., min_length=1)
    quantity: int = Field(..., gt=0)
    price: float = Field(..., gt=0)
    customer: str

    @property
    def total_amount(self) -> float:
        return self.quantity * self.price
