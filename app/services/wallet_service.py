import random
from datetime import datetime

from app.data.db import *
from app.repositories.transactions_repo import TransactionsRepository
from app.repositories.users_repo import UserRepository
from app.repositories.wallets_repo import WalletRepository
from app.models import *

users_obj = UserRepository()
wallet_obj = WalletRepository()
transactions_obj = TransactionsRepository()

def fetch_wallets():
    wallets = wallet_obj.get_all_wallets()
    for key, wallet in wallets.items():
        print("wallet:",wallet['id'],"Balance: ", round(wallet['balance'],2))

def check_balance( wallet: int):
    filtered_wallet = wallet_obj.get_wallet_by_id(wallet)
    if len(filtered_wallet):
        return filtered_wallet['balance']
    else:
        print("Invalid Wallet ID entered")
        return

def transfer( src, dest, amount: float):
    source = wallet_obj.get_wallet_by_id(src)
    destination = wallet_obj.get_wallet_by_id(dest)

    if not len(source) or not len(destination):
        print("Invalid wallet ids entered")

    if amount > source['balance']:
        print("Insufficient Balance")
        return

    source['balance'] = source['balance'] - amount
    destination['balance'] = destination['balance'] + amount

    wallet_obj.update_balance(src, source['balance'])
    wallet_obj.update_balance(dest, destination['balance'])

    trsn = Transactions(id=random.randint(1,50000),src=src, dest=dest,amount=amount,remarks="Transfer", transaction_time=datetime.now())
    transactions_obj.add_wallet_transaction(trsn)
    print("Transfer Successful")
    return

def topup( wallet, amount):
    filtered_wallet = wallet_obj.get_wallet_by_id(wallet)

    if not len(filtered_wallet):
        print("Invalid Wallet ID")
        return

    trsn = Transactions(id=random.randint(1,50000),src=None, dest=wallet,amount=amount,remarks=f"Topup of amount {amount}", transaction_time=datetime.now())

    transactions_obj.add_wallet_transaction(trsn)
    filtered_wallet['balance'] = filtered_wallet['balance'] + amount
    wallet_obj.update_balance(wallet, filtered_wallet['balance'])
    print("Topup Successful")
    return

def withdraw( id, amount):
    wallets = wallet_obj.get_wallet_by_id(id)

    if not len(wallets):
        print("Invalid wallet ID.")
        return

    if wallets['balance'] < amount:
        print("Insufficient Amount")
        return

    wallets['balance'] = wallets['balance'] - amount
    wallet_obj.update_balance(id, wallets['balance'])
    trsn = Transactions(id=random.randint(1,50000),src=id, dest=None,amount=amount,remarks=f"Withdrawl of amount {amount}", transaction_time=datetime.now())
    transactions_obj.add_wallet_transaction(trsn)
    print("withdrawal successful.")
    return

def fetch_statements( wallet_id):
    statements = transactions_obj.get_wallet_transactions(wallet_id)
    for st in statements:
        if st['src'] == wallet_id:
            print("Amount of", st['amount'],  "Debited to ", st['dest'], "on ", st['transaction_time'].date())
        if st['dest'] == wallet_id:
            if st['src'] :
                print("Amount of", st['amount'],  "Credited to ", st['dest'], "on ", st['transaction_time'].date())
            else:
                print("Topup of", st['amount'],  "Credited to ", st['dest'], "on ", st['transaction_time'].date())

    return