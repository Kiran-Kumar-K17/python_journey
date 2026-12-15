from typing import List, Dict, Optional
from pydantic import BaseModel


class Address(BaseModel):
    street: str
    city: str
    postal_code: str


class User(BaseModel):
    id: int
    name: str
    address: Address


class Comment(BaseModel):
    id: int
    content: str
    replies: Optional[List["Comment"]] = None


Comment.model_rebuild()

address = Address(street="#12-Street", city="My City", postal_code="1000")

user = User(id=1, name="Kiran", address=address)

comment = Comment(
    id=1,
    content="Hello",
    replies=[
        Comment(
            id=2,
            content="How Are You",
        ),
        Comment(
            id=3,
            content="Iam Fine",
        ),
    ],
)
