n=int(input("enter the no.of drivers"))
ins=0
notins=0
count=1
while count<=n:
    MS=int(input("type 1 if married and o if not"))
    GD=int(input("gender(o if male and 1 if female)"))
    AGE=int(input("enter the age"))
    if MS==0:
        print("approved")
        ins+=1
    elif MS==1 and GD==0 and AGE>30:
        print("approved")
        ins+=1
    elif MS==1 and GD==1 and AGE>25:
        print("approved")
        ins+=1
    else:
        print("not approved")
        notins+=1
    count+=1
print("approved:",ins)
print("not approved",notins)
print("percentage of approved",(ins/n)*100)