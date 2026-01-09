from fastapi import FastAPI
from app.database import create_tables
from app.routers import auth_routes, product_routes

app = FastAPI(title="Multi-Company Secure API")

@app.on_event("startup")
def startup():
    create_tables()

app.include_router(auth_routes.router)
app.include_router(product_routes.router)
