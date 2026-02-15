from app.services.wallet_service import *

def digital_wallet():
    while True:
        print("1. Check Balance \n 2. Transfer Money \n 3. Topup Wallet \n 4. Withdrawal \n 5. View Statement \n 9. Exit")
        
        choice = int(input())

        if choice == 1:
            print('Available Wallets:')
            fetch_wallets()


        if choice == 2:
            print('Available Wallets:')
            fetch_wallets()

            print("Enter source wallet: ")
            source = int(input())
            print("Enter destination wallet: ")
            dest = int(input())
            print("Enter Amount to be transferred: ")
            amount = float(input())

            transfer(source, dest, amount)

        if choice == 3:
            print('Available Wallets:')
            fetch_wallets()
            print("Select Wallet: ")
            wallet = int(input())
            print("Topup Amount: ")
            amount = float(input())
            topup(wallet, amount)

        if choice == 4:

            print('Available Wallets:')
            fetch_wallets()
            print("Select Wallet: ")
            wallet = int(input())
            print("Enter Amount to be withdrawn: ")
            amount = float(input())
            withdraw(wallet, amount)

        if choice == 5:

            print('Available Wallets:')
            fetch_wallets()
            print("Select Wallet: ")
            wallet = int(input())

            print(fetch_statements(wallet))

        if choice == 9:
            exit()

            