from uuid import UUID
from pydantic import BaseModel, Field
from decimal import Decimal

class Book(BaseModel):
    uuid: UUID
    title: str = Field(min_length=1, strict=True)
    author: str = Field(min_length=1, strict=True)
    publishedAt: int = Field(gt=0, strict=True)
    isAvailable: bool = Field(strict=True)