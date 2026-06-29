from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from typing import List
from pydantic import BaseModel
from datetime import datetime
import json
import random
import string
from app.database import get_db
from app.models.order import Order

router = APIRouter(prefix="/orders", tags=["Orders"])

# Schema for order items
class OrderItem(BaseModel):
    product_id: int
    product_name: str
    price: float
    quantity: int

# Schema for creating an order
class OrderCreate(BaseModel):
    customer_name: str
    customer_phone: str
    customer_email: str
    delivery_address: str
    items: List[OrderItem]
    total_price: float

# Schema for order response
class OrderResponse(BaseModel):
    id: int
    order_id: str
    customer_name: str
    customer_phone: str
    customer_email: str
    delivery_address: str
    items: str
    total_price: float
    status: str
    created_at: datetime

    class Config:
        from_attributes = True

def generate_order_id():
    chars = string.ascii_uppercase + string.digits
    return "STUJI-" + "".join(random.choices(chars, k=6))

# POST create order
@router.post("/", response_model=OrderResponse)
def create_order(order: OrderCreate, db: Session = Depends(get_db)):
    order_id = generate_order_id()

    db_order = Order(
        order_id=order_id,
        customer_name=order.customer_name,
        customer_phone=order.customer_phone,
        customer_email=order.customer_email,
        delivery_address=order.delivery_address,
        items=json.dumps([item.model_dump() for item in order.items]),
        total_price=order.total_price,
        status="pending"
    )

    db.add(db_order)
    db.commit()
    db.refresh(db_order)
    return db_order

# GET all orders
@router.get("/", response_model=List[OrderResponse])
def get_orders(db: Session = Depends(get_db)):
    return db.query(Order).all()

# GET single order
@router.get("/{order_id}", response_model=OrderResponse)
def get_order(order_id: str, db: Session = Depends(get_db)):
    order = db.query(Order).filter(Order.order_id == order_id).first()
    if not order:
        raise HTTPException(status_code=404, detail="Order not found")
    return order