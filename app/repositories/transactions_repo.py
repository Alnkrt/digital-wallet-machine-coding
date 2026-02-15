from app.data.db import wallet_transaction_index, transactions
from app.models import Transactions

class TransactionsRepository:
    def __init__(self):
        pass

    def get_wallet_transactions(self, wallet_id: str) -> list:
        transactions = wallet_transaction_index[wallet_id]
        return transactions

    def delete_wallet_transaction(self, wallet_id: str, transaction_id: str) -> bool:
        transaction = wallet_transaction_index[wallet_id]
        wallet_transaction_index[transaction['src']].remove(transaction_id)
        wallet_transaction_index[transaction['dest']].remove(transaction_id)
        transactions.remove(transaction_id)

        return True

    def add_wallet_transaction(self, transaction: Transactions):
        trsn = transaction.model_dump()
        wallet_transaction_index[trsn['src']].append(trsn)
        wallet_transaction_index[trsn['dest']].append(trsn)
        transactions[trsn['id']] = trsn
        return True