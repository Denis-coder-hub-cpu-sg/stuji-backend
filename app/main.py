from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.database import engine
from app import models
from app.routers import products, orders, auth

models.Product.__table__.create(bind=engine, checkfirst=True)
models.Order.__table__.create(bind=engine, checkfirst=True)
models.User.__table__.create(bind=engine, checkfirst=True)

app = FastAPI(
    title="STUJI Furniture API",
    description="Backend API for STUJI Furniture e-commerce website",
    version="1.0.0"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:4200", "https://stuji-furniture-website.vercel.app"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(products.router)
app.include_router(orders.router)
app.include_router(auth.router)

@app.get("/")
def root():
    return {"message": "Welcome to STUJI Furniture API 🛍️"}

@app.get("/health")
def health_check():
    return {"status": "healthy", "api": "STUJI Furniture API v1.0"}