from fastapi import FastAPI
from database import engine
from models import Base
from routers import auth, transactions

app = FastAPI(title="API Bancária", version="1.0.0")

app.include_router(auth.router, prefix="/auth")
app.include_router(transactions.router, prefix="")

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)