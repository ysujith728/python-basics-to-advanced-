n=int(input("enter no of items"))
maximum=int(input("enter first value"))
counter=1
while counter<n:
    n2=int(input("enter the next value"))
    if n2>maximum:
        maximum=n2
    counter+=1
print("max value is:",maximum)