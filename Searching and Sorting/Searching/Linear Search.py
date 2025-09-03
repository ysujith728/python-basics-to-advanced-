# Linear Search
pos=0
def linear_search(lst,num):
    for i in lst:
        if lst[i]==num:
            globals()['pos']=i
            return True
        else:
            return False

lst=[1,3,5,2,8,7,6]
num=9

if linear_search(lst,num):
    print("Found at",pos)
else:
    print("Not Found")
