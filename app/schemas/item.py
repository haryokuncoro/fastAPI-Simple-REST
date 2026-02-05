from pydantic import BaseModel, Field

class ItemBase(BaseModel):
    name: str = Field(min_length=1)

class ItemCreate(ItemBase):
    pass

class ItemResponse(ItemBase):
    id: int

    class Config:
        from_attributes = True
