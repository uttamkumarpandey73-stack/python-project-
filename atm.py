chance=3
balance=250000
while chance>=0:
    password=int(input("Enter the password="))
    if password==1234:
        p=int(input("1=>check balnce\n2=>widraw\n3=>add money\n=>"))
        if p==1:
            print(balance)
        elif p==2:
            cash=int(input("Enter amount="))
            if balance-cash<=0:
                print("insuficient balance")
            else:
                print("widraw succesful")
                balance=balance-cash
        elif p==3:
                cash=int(input("Enter amount="))  
                balance=balance+cash
                print("process succesful") 
        else:
            print("enter correct option")
        chance=chance-1