balance=5000
withdraw=3000
if balance>=withdraw:
    balance=balance-withdraw
    print("withdrawal successful")
else:
    print("you do not have the money")