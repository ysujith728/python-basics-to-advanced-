first_number=0
second_number=1
z=int(input("enter the number of terms:"))
print(first_number,second_number,end=",")
i=2
while(i<z):
    nxt_number=first_number+second_number
    print(nxt_number,end=",")
    first_number=second_number
    second_number=nxt_number
    i+=1