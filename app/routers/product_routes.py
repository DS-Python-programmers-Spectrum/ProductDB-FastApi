from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.models import Product
from app.schemas import ProductCreate
from app.dependencies import get_company_db, get_current_user

router = APIRouter()

@router.post("/products")
def create_product(
    product: ProductCreate,
    db: Session = Depends(get_company_db),
    user=Depends(get_current_user)
):
    new_product = Product(name=product.name, price=product.price)
    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    return new_product
@router.get("/products")
def list_products(
    db: Session = Depends(get_company_db),
    user=Depends(get_current_user)
):
    return db.query(Product).all()
