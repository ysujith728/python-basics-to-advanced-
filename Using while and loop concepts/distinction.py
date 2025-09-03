k=int(input("enter the no.of students"))
count=1
dist=0
nodist=0
while count<=k:
    CFA=int(input("press 1 if cleared in first attempt, else press0 "))
    CGPA=float(input("CGPA:"))
    PP=int(input("press 1 if published, else press0 "))
    Intern=int(input("press 1 if did intern,else press 0"))
    if(CFA==1 and CGPA>=8 and PP==1 and Intern==1):
        dist+=1
    else:
        nodist+=1
    count+=1
print("distinction:",dist)
print("no distinction",nodist)
print("distinction percentage",(dist/k)*100)            