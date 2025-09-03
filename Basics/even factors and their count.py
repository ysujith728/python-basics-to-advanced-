d=int(input("enter any number:"))
i=0
count=0
while i<=d:
    i+=2
    if d%i==0:
        print(i,end=",")
        count+=1
print("count is",count)
        