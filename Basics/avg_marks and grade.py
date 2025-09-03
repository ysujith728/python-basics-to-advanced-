totalmarks=0
avg_marks=0
marks=0
count=0
while(marks!=-1):
    marks=int(input("enter the marks(0-100)"))
    count+=1
    totalmarks=totalmarks+marks
avg_marks=(totalmarks+1)/(count-1)
if(avg_marks>=90):
    print("grade A")
if(avg_marks>=80):
    print("grade B")
elif(avg_marks>=70):
    print("grade C")
elif(avg_marks>=50):
    print("grade D")
else:
    print("grade F")
                    