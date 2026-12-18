#Coding1

class InsufficientBalanceError(Exception):
    pass
try:
    balance=55000
    amount=int(input("Enter a amount: "))
    if amount>balance:
        raise InsufficientBalanceError("Insufficient balance")
    else:
        balance=balance-amount
        print("amount credited",f"\n Balance remaining : {balance}")
except Exception as e:
    print(e)
finally:
    print("")