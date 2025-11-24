from pydantic import BaseModel, Field
from typing import List
import datetime

class TransactionCreate(BaseModel):
    type: str = Field(..., description="Tipo: deposit ou withdraw")
    amount: float = Field(..., gt=0, description="Valor positivo")

class TransactionOut(BaseModel):
    id: int
    type: str
    amount: float
    timestamp: datetime.datetime
    class Config:
        orm_mode = True

class StatementOut(BaseModel):
    balance: float
    transactions: List[TransactionOut]

class AccountCreate(BaseModel):
    username: str
    password: str

class Token(BaseModel):
    access_token: str
    token_type: str