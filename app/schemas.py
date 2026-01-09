from pydantic import BaseModel

class LoginRequest(BaseModel):
    username: str
    password: str
    company: str
from pydantic import BaseModel

class ProductCreate(BaseModel):
    name: str
    price: float
