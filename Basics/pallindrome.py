n=int(input("enter any number"))
x=n
i=0
while(n>0):
    a=n%10
    i=10*i+a
    n=n//10
if x==i:
    print("number is pallindrome")    
else:
    print("number is not pallindrome")


    
