######### DIVIDE & CONQUER AND QUICKSORT 🚩 ##########

# EXERCISES 🚩
# 4.1 Write out the code for the earlier sum function.
# 4.2 Write a recursive function to count the number of items in a 
# list.
# 4.3 Write a recursive function to find the maximum number in a 
# list.
# 4.4 Remember binary search from chapter 1? It’s a D&C algorithm, 
# too. Can you come up with the base case and recursive case for 
# binary search?

nums = [2, 3, 12, 5]

# 4.1
def sum_with_recursion(arr, index):
    if index <= 0:
        return 0
    return sum_with_recursion(arr, index - 1) + arr[index - 1]

print(sum_with_recursion(nums, len(nums)))

# 4.2
def count_with_recursion(arr):
    if not arr:
        return 0

    return 1 + count_with_recursion(arr[1:])

print(count_with_recursion(nums))

# 4.3
def find_max_with_recursion(arr):
    if len(arr) == 1:
        return arr[0]
    
    max_of_rest = find_max_with_recursion(arr[1:])

    return max(arr[0], max_of_rest)

print(find_max_with_recursion(nums))

# 4.4
def binary_search_recursion(arr, item, low, high):
    if low > high:
        return None

    mid = (low + high) // 2
    guess = arr[mid]

    if guess == item: 
        return mid
    elif guess > item: 
        high = mid - 1
    else: 
        low = mid + 1

    return binary_search_recursion(arr, item, low, high)

print(binary_search_recursion(nums, 12, 0, len(nums) - 1))

# Quicksort 🚩
def quicksort(array):
    if len(array) < 2:
        return array 
    else:
        pivot = array[0]
        less = [i for i in array[1:] if i <= pivot] 
        greater = [i for i in array[1:] if i > pivot] 

        return quicksort(less) + [pivot] + quicksort(greater)
    
print(quicksort([10, 5, 2, 3]))

# Recap 🚩
# • D&C works by breaking a problem down into smaller and smaller 
# pieces. If you’re using D&C on a list, the base case is probably an 
# empty array or an array with one element.
# • If you’re implementing quicksort, choose a random element as the 
# pivot. The average run time of quicksort is O(n log n)!
# • Given two algorithms with the same big O running time, one can be 
# consistently faster than the other. That’s why quicksort is faster than 
# merge sort.
# • The constant almost never matters for simple search versus binary search 
# because O(log n) is so much faster than O(n) when your list gets big.