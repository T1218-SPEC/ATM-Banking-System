import datetime
import pandas as pd

account= [
    1234, 
    1235,
    8790
]

user_balance = {
    1234: 800.00,
    1235: 100.0,
    8790: 89.00
}

transaction = []

attempt = 3
logIN = None

def home_page():
    global logIN, attempt
    while attempt >0: 
        try:
            pin=int(input("enter your pin: "))
        except ValueError:
            print('enter correct pin number not words')
            continue
    
        if pin in account:
            logIN = pin
            x = datetime.datetime.now()
            print("you log in at:", x)
            print(f"you successfully log in as user {logIN}")
            break
        else:
            attempt -= 1
            print(f"incorrect pin, attempt left: {attempt}")
            continue
        if attempt == 0:
            print(f"attempt left {attempt} try again later")
                

def balance():
    global logIN, user_balance
    if not logIN:
        print("first enter pin")
        return 
    current_balance = user_balance[logIN]
    print(f"your available balance R{current_balance}")
    
    transaction.append({
        "action": "check_balance",
        "action_time": datetime.datetime.now(),
        'current_balance': current_balance,
        "balance": user_balance[logIN]
    })
def deposit():
    global logIN, user_balance
    if not logIN:
        print("first enter pin")
        return
    try:
        amount_to_deposit = float(input("enter amount you wanna deposit: R"))
    except ValueError:
        print("enter number not words")
        
    user_balance[logIN] += amount_to_deposit
    print("you deposited", amount_to_deposit)
    print(f"available balance R{user_balance[logIN]}")
    
    transaction.append({
        "action": "deposit",
        "action_time": datetime.datetime.now(),
        'amount_to_deposit': amount_to_deposit,
        "balance": user_balance[logIN]
    })
def withdraw():
    global logIN, user_balance
    if not logIN:
        print("first enter pin")
        return
    while True:
        try:
            amount=float(input("enter amount you wanna withdraw: R"))
        except ValueError:
            print("enter number not words")
            continue
    
        if amount > user_balance[logIN]:
            print(f"you cannot withdraw amount that exceed balance available balance: R{user_balance}")
            break
        else:
            user_balance[logIN] -= amount
            print(f"withdrawal was successfully, available balance: R{user_balance[logIN]}")
            break
    
    transaction.append({
        "action": "withdraw",
        "action_time": datetime.datetime.now(),
        'amount': amount,
        "balance": user_balance[logIN]
    })
        
    
def bank_statement():
    global logIN
    if not logIN:
        print('first enter pin')
        return
    
    if not transaction:
        print("no transaction found")
        return
    
    df = pd.DataFrame(transaction)
    print(df)

def menu():
    while True:
        print("1. home tab")
        print("2. balance option")
        print("3. deposit option")
        print("4. withdraw option")
        print("5. bank statement option")
        print("6. exit")

        try:
            choice=int(input('enter choice from [1-5] '))
        except ValueError:
            print("enter numbers not words")
            continue

        if choice == 1:
            home_page()
        elif choice == 2:
            balance()
        elif choice == 3:
            deposit()
        elif choice == 4:
            withdraw()
        elif choice == 5:
            bank_statement()
        elif choice == 6:
            print("exit")
            break
        else:
            print("page is not found")

menu()




    

    

    







    
        
    

    
    


    







    

    



        
    
    
                 
