regularcost=10
premiumcost=15
vipcost=25
bill=0
n=10
reg=0
prem=0
vip=0
while(n!=0):
    choice=int(input("1.regular\n2.premium\n3.vip\n4.give bill\nenter your choice from above"))
    if choice==1:
        reg=int(input("enter the number of regular tickets u want to buy:"))
        if reg>=5:
            bill+=(90/100)*10*reg
        else:
            bill+=10*reg
    elif choice==2:
        prem=int(input("enter number ofpremium tickets u want:"))
        if prem>=3:
            bill+=(85/100)*15*prem
        else:
            bill+=15*prem
    elif choice==3:
        vip=int(input("enter number of vip tickets u want:"))
        if vip>=1:
            bill+=(25*vip)-5
    else:
       print("number of regular tickets:",reg)
       print("number of premium tickets:",prem)
       print("number of vip tickets:",vip)
       print("your bill is",bill)
       break
            

                     

