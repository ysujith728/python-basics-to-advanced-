cust=int(input("enter the number of customers:"))
dosa=0
idly=0
vada=0
upma=0
bill=0
i=1
while(i<=cust):
    choice=int(input("1.dosa,2.idly,3.vada,4.upma,5.give bill"+"\n"+"enter your choice"))
    if(choice==1):
        bill+=100
        dosa+=1
    elif(choice==2):
        bill+=30
        idly+=1
    elif(choice==3):
        bill+=40
        vada+=1
    elif(choice==4):
        bill+=20
        upma+=1
    else:
        print("your bill is:",bill)
        i+=1
print("no of dosas sold:",dosa) 
print("no of idly sold:",idly)   
print("no of vada sold:",vada)   
print("no of upma sold:",upma)              

