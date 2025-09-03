n=int(input("enter any number"))
i=0
count=0
while i<n:
    i+=1
    if(n%i==0):
        count+=1
if count==2:
    print(n,"is a prime number")    
else:
    print(n,"is a composite number")    