from uuid import UUID
from pydantic import BaseModel, Field

class Book(BaseModel):
    uuid: UUID
    title: str = Field(min_length=1, strict=True)
    author: str = Field(min_length=1, strict=True)
    published_at: int = Field(gt=0, strict=True)
    is_available: bool = Field(strict=True)