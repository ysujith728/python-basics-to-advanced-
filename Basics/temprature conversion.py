temp=0
choice=0
while(choice!="2"):
    temp=int(input("enter the temperature in celcius"))
    print("1.convert the temperature into fahrenheit"+"\n"+"2.exit")
    choice=int(input("enter your choice"))
    if(choice==1):
        temp=(temp*(9/5))+32
        print("temperature in fahrenheit is",temp)
    else:
        break    
     
     