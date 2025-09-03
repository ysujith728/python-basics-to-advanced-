# Binary Search
lst = [1, 4, 6, 7, 9, 12, 15]
num = 6
def binary_search(lst, num):
    l = 0
    u = len(lst) - 1
    while l <= u:
        mid =int((l + u)/2)
        print(mid)
        if lst[mid] == num:
            global pos
            pos=mid
            return True
        else:
            if lst[mid] < num:
                l = mid + 1
            else:
                u = mid - 1
    return False
if binary_search(lst, num):
    print("Found at", pos + 1)
else:
    print("Not Found")

