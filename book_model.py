from pydantic import BaseModel, Field

class Book(BaseModel):
    id: int = Field(min=1, strict=True)
    title: str = Field(min_length=1, strict=True)
    author: str = Field(min_length=1, strict=True)
    published_at: int = Field(gt=0, strict=True)
    is_available: bool = Field(strict=True)