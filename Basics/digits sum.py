n=int(input("enter any number:"))
digits_sum=0
while(n>0):
    d=n%10
    digits_sum+=d
    print("digit start is:",d,"digits sum is:",digits_sum)
    n=int(n/10)
