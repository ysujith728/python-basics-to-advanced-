# Insertion Sort
def insertionSort(arr):
    print(arr)
    n = len(arr) 
    if n <= 1:
        return 
    for i in range(1, n):
        key = arr[i]
        while i > 0 and arr[i-1] > key:
            arr[i-1],arr[i]=arr[i],arr[i-1]
            i-=1
            
        print(arr)
arr = [12, 11, 13, 5, 6]
insertionSort(arr)
arr.reverse()
print(arr)