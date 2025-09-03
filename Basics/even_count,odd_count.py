even_count=-1
odd_count=0
number=10
while number!=0:
    number=int(input("enter any number"))
    if(number%2==0):
        even_count+=1
    else:
        odd_count+=1
print(even_count,odd_count)              