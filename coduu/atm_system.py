def atm():
        balance= 10000
        for  j in range(3):
            pin = int(input("enter your pin to start the process..  :"))
            if pin == 1234:
                
                while True:
                    inside = int(input("click 1 for Check Balance \n" 
                    "click 2 for Deposit Money. \n" \
                    "click 3 for Withdraw Money \n" \
                    "click 4 for Exit\n"
                    "enter what you want to do ")) 


                    if inside == 1:
                        print(f"your balance is {balance} \n")

                    elif inside == 2:
                        deposit = int(input(f"your current balance is {balance} enter how many rupees you want ot deposit :"))
                        balance= balance+deposit
                        print(f"now your currunt balance is {balance} \n")

                    elif inside == 3:
                        withdraw = int(input(f"your current balance is {balance} enter how many rupees you want ot withdraw :"))
                        if balance<withdraw:
                            print("you dont haev enough money to withdraw")
                        else:   
                            balance= balance-withdraw
                            print(f"now your currunt balance is {balance} \n")

                    elif inside == 4:
                        print(f"thank you for using our atm \n"
                        f"your currunt balance is {balance} \n")
                        return
                    
                    else:
                        print("invalide choice try again")
                        
            else:
                    print(f"wrong pin , {2 -j} attemp left")
        else:
                print("card is bloacked")
            



atm()





    
    