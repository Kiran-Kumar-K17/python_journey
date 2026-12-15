from pydantic import BaseModel


class User(BaseModel):
    id: int
    name: str
    is_active: bool


input_data = {"id": 100, "name": "Kiran", "is_active": True}

user = User(**input_data)
print(user)
