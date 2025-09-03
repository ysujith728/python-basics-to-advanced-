number=int(input("enter any number:"))
n=0
while(number>0):
    digit=number%10
    if(digit>n):
        n=digit
    number=number//10    
print(n)    
    