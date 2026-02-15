from app.data.db import wallets, wallet_user_index
from app.models import Wallet

class WalletRepository:
    def __init__(self):
        pass

    def get_all_wallets(self):
        return wallets

    def get_wallet_by_id(self, wallet_id):
        return wallets[wallet_id]

    def get_wallet_by_user_email(self, user_email):
        wallets = wallet_user_index[user_email]
        return wallets

    def add_wallet(self, wallet: Wallet, user_email):
        wallets[wallet.id] = wallet.model_dump()
        wallet_user_index[user_email].append(wallet)
        return True

    def delete_wallet(self, wallet_id):
        wallet = wallets[wallet_id]
        wallet_user_index[wallet['user_email']].remove(wallet)
        wallets.pop(wallet_id)
        return True

    def update_balance(self, wallet_id, amount):
        wallets[wallet_id]['balance'] = amount