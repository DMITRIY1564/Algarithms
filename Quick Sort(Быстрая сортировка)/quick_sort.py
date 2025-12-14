def quick_sort(arr):

    if len(arr) <= 1:
        return arr
    
    pivot = arr[0]

    left = []
    right = []
    equal = []

    for x in arr:

        if x < pivot:
            left.append(x)
        elif x > pivot:
            right.append(x)
        else:
            equal.append(x)

    
    return quick_sort(left) + equal + quick_sort(right)

numbers = [23, 43, -2, 342, 5, 0]
sorted_numbers = quick_sort(numbers)
print(sorted_numbers)