x=int(input("enter the x cordinate of centre of circle:"))
y=int(input("enter the y cordinate of centre of circle:"))
x1=int(input("enter the x cordinate of point"))
y1=int(input("enter the y cordinate of point"))
r=x**2+y**2
if(((x-x1)**2+(y-y1)**2)**(1/2)<r**2):
    print("point is inside circle")
elif(((x-x1)**2+(y-y1)**2)**(1/2)>r**2):
    print("point is outside circle")
elif(((x-x1)**2+(y-y1)**2)**(1/2)==r**2):
    print("point is on circle")

