pin = int(input("please enter the pin:"))
if(pin==1234):
    balance=int(input("enter your current balance:"))
while(pin==1234):
    print("withdrawl(w),balance(b),deposit(d),exit(e)"+"\n"+"choose any one of the above options")
    choice=input("enter your choice:")
    if(choice=="w"):
        wit=int(input("enter the amount to be withdrawed:"))
        if(wit<=balance):
           balance=balance-wit
        else:
            print("invalid balance")
    elif(choice=="d"):
        dep=int(input("enter the amount to be deposited:"))
        balance=balance+dep
    elif(choice=="b"):
        print("your current bal is",balance)
    elif(choice=="e"):
        break      
    print("your balance is:",balance)
else:
    print("invalid pin")
        


    

    


