def binary_search(arr, search, low, high):
    if high >= low:
        mid = (high + low) // 2
        if arr[mid] == search:
            print("Search element found in index", mid)
        elif arr[mid] > search:
            return binary_search(arr, search, low, mid - 1)
        else:
            return binary_search(arr, search, mid + 1, high)
    else:
        print("Search element not found in the array")

list = [1, 2, 3, 4, 5]
binary_search(list, 4, 0, len(list) - 1)
