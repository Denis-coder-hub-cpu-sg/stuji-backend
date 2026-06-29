from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel
from app.database import get_db
from app.models.product import Product

router = APIRouter(prefix="/products", tags=["Products"])

# Schema for product response
class ProductResponse(BaseModel):
    id: int
    name: str
    category: str
    price: float
    original_price: float
    rating: float
    reviews: int
    description: str
    image: str
    badge: str
    in_stock: bool

    class Config:
        from_attributes = True

# Schema for creating a product
class ProductCreate(BaseModel):
    name: str
    category: str
    price: float
    original_price: float
    rating: float = 0.0
    reviews: int = 0
    description: str
    image: str
    badge: str = ""
    in_stock: bool = True

# GET all products
@router.get("/", response_model=List[ProductResponse])
def get_products(db: Session = Depends(get_db)):
    return db.query(Product).all()

# GET single product by ID
@router.get("/{product_id}", response_model=ProductResponse)
def get_product(product_id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")
    return product

# POST create a product (admin only for now)
@router.post("/", response_model=ProductResponse)
def create_product(product: ProductCreate, db: Session = Depends(get_db)):
    db_product = Product(**product.model_dump())
    db.add(db_product)
    db.commit()
    db.refresh(db_product)
    return db_product