from fastapi import FastAPI
from app.routers import user_routers, order_routers

app = FastAPI()

app.include_router(user_routers.router)
app.include_router(order_routers.router)