from banking_exceptions import MoneyNotEnoughError, PINCodeError, UnderageTransactionError,MoneyIsNegativeError

pin_code, acc_balance, age = [int(el) for el in input().split(", ")]

token = input()


while token != "End":
    cmd, *key = token.split("#")
    money = int(key[0])

    if cmd.startswith("Send"):
        pin_entered = int(key[-1])

        if money > acc_balance:
            raise MoneyNotEnoughError("Insufficient funds for the requested transaction")

        if pin_entered != pin_code:
            raise PINCodeError("Invalid PIN code")

        if age < 18:
            raise UnderageTransactionError("You must be 18 years or older to perform online transactions")

        acc_balance -= money

        print(f"Successfully sent {money:.2f} money to a friend")
        print(f"There is {acc_balance:.2f} money left in the bank account")

    elif cmd.startswith("Receive"):
        if money < 0:
            raise MoneyNotEnoughError("The amount of money cannot be a negative number")
        money /= 2

        acc_balance += money

        print(f"{money:.2f} money went straight into the bank account")

    token = input()