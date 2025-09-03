start=int(input("start:"))
end=int(input("end:"))
number=start
for number in range(start,end+1):
    digit_sum=0
    digit_mul=1
    n=number
    while(n>0):
        digit=n%10
        digit_sum+=digit
        digit_mul*=digit
        n=int(n/10)
        
    print(digit_sum,digit_mul)