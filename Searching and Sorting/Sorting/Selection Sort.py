#Selection Sort
def selection_sort(arr):
    size = len(arr)
    for i in range(size):
        min_index = i
        for j in range(i + 1, size):
            if arr[j] < arr[min_index]:
                min_index = j
        if min_index != i:  # Only swap if min_index has changed 
            arr[i], arr[min_index] = arr[min_index], arr[i]
        print(arr)
    return arr

arr = [5, 3, 8, 6, 7, 2]
print(selection_sort(arr))
