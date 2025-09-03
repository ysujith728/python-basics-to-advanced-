x=int(input("x"))
y=int(input("y"))
if(x>y):
    n=x
else:
    n=y
b=0
i=1
while i<=n:
    if(x%i==0 and y%i==0):
        b=i
    i+=1
print("hcf:",b)            

