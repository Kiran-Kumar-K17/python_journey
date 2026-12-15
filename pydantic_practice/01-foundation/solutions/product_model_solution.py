from pydantic import BaseModel


class Product(BaseModel):
    id: int
    name: str
    price: float
    in_stock: bool


input_data = {"id": 100, "name": "Laptop", "price": 5000.0, "in_stock": True}

product = Product(**input_data)
print(product)
