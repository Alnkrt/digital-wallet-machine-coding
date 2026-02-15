from pydantic import BaseModel


class Wallet(BaseModel):
    id: int
    balance: float
    user_email: str
    bank: str
