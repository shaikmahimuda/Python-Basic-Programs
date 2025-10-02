def linear_search(arr, key):
    for i, val in enumerate(arr):
        if val == key:
            return i
    return -1
print("Index of 3:", linear_search([1,2,3,4], 3))