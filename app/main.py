import string

from fastapi import FastAPI
from app.driver import digital_wallet
from app.models import *
import random
from datetime import datetime, timedelta
from app.data.db import *
from app.services.wallet_service import users_obj, wallet_obj, transactions_obj

app = FastAPI(title='digital-wallet-app', version=1.0)


def random_string(length: int = 8) -> str:
    return ''.join(random.choices(string.ascii_letters, k=length))


def initialize_data(num_users: int = 5, num_wallets: int = 3, num_transactions: int = 10):
    # ---- USERS ----
    for i in range(1, num_users + 1):
        user = User(
            id=i,
            name=random_string(),
            pan_number=random_string(10),
            address=random_string(15),
            email=f"user{i}@mail.com"
        )
        users_obj.add_user(user)

    # ---- WALLETS ----
    for i in range(1, num_wallets + 1):
        wallet = Wallet(
            id=i,
            balance=round(random.uniform(0, 10000), 2),
            user_email=f"user{i}@mail.com",
            bank=random.choice(["HDFC", "ICICI", "SBI", "AXIS"])
        )
        wallet_obj.add_wallet(wallet, f"user{i}@mail.com")

    # ---- TRANSACTIONS ----
    for i in range(1, num_transactions + 1):
        txn = Transactions(
            id=i,
            src=random.choice([None] + list(range(1, num_wallets + 1))),
            dest=random.randint(1, num_wallets),
            amount=round(random.uniform(10, 5000), 2),
            transaction_time=datetime.now() - timedelta(
                minutes=random.randint(0, 1000)
            ),
            remarks=random_string(12)
        )
        transactions_obj.add_wallet_transaction(txn)

@app.on_event('startup')
def startup():

    initialize_data()
    digital_wallet()
