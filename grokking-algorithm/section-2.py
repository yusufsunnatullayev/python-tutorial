######### SELECTION SORT 🚩 ##########

def findSmallest(arr): 
    smallest = arr[0] 
    smallest_index = 0 
    for i in range(1, len(arr)):
        if arr[i] < smallest:
            smallest = arr[i]
            smallest_index = i
    return smallest_index

def selectionSort(arr):
    newArr = []
    copiedArr = list(arr)
    for i in range(len(copiedArr)):
        smallest = findSmallest(copiedArr) 
        newArr.append(copiedArr.pop(smallest))
    return newArr

print(selectionSort([5, 3, 6, 2, 10]))

# Recap 🚩
# • Your computer’s memory is like a giant set of drawers.
# • When you want to store multiple elements, use an array or a linked 
# list.
# • With an array, all your elements are stored right next to each other.
# • With a linked list, elements are strewn all over, and one element stores 
# the address of the next one.
# • Arrays allow fast reads.
# • Linked lists allow fast inserts and deletes.