def binary_search(search,target):
    if not search:
        return -1
    
    lower = 0
    upper = len(search) - 1
    
    while lower < upper:
        middle = (upper + lower) // 2
        
        if search[middle] == target:
            return middle
        elif target > search[middle]:
            lower = middle + 1
        elif target < search[middle]:
            upper = middle - 1
    
    if lower > 0 and abs(search[lower-1] - target) < abs(search[lower] - target):
        return lower - 1
    return lower


def quicksort(sort_list):
    if len(sort_list) <= 1:
        return sort_list
    
    pivot_index = len(sort_list) // 2
    pivot = sort_list[pivot_index]
    
    less_than_pivot = []
    equal_to_pivot = []
    greater_than_pivot = []
    
    for num in sort_list:
        if num < pivot:
            less_than_pivot.append(num)
        elif num == pivot:
            equal_to_pivot.append(num)
        else:
            greater_than_pivot.append(num)
    return quicksort(less_than_pivot) + equal_to_pivot + quicksort(greater_than_pivot)

