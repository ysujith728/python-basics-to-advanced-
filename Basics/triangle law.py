x1=int(input("enter the value of x1:"))
y1=int(input("enter the value of y1:"))
x2=int(input("enter the value of x2:"))
y2=int(input("enter the value of y2:"))
x3=int(input("enter the value of x3:"))
y3=int(input("enter the value of y3:"))
d12=((x1-x2)**2+(y1-y2)**2)**(1/2)
d23=((x2-x3)**2+(y2-y3)**2)**(1/2)
d31=((x3-x1)**2+(y3-y1)**2)**(1/2)
if(d12+d23>d31 and d23+d31>d12 and d31+d12>d23):
    print("valid triangle")
else:
    print("invalid triangle")        