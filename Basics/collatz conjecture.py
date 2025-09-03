while True:
    number=int(input("\n"+"enter a number(0 to exit)"))
    if(number==0):
        break
    while(number!=1 and number>1):
        if(number%2==0):
            b=number/2
        else:
            b=number*3+1
        number=b
        print(b,end=",")