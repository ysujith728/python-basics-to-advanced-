# Bubble sort

def bubble_sort(arr):
    print(arr)
    for i in range(len(arr)-1,0,-1):
        swapped = False
        for j in range(i):
            if arr[j]>=arr[j+1]:
                swapped = True
                arr[j],arr[j+1]=arr[j+1],arr[j]
        if not swapped:
            break
        print(arr)
    return arr
arr=[5,3,8,6,7,2]
print(bubble_sort(arr))

