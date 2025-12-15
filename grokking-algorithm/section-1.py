######### BINARY SEARCH 🚩 ##########

def binary_search(arr, item):
    low = 0 
    high = len(arr) - 1
    while low <= high: 
        mid = (low + high) // 2 
        guess = arr[mid]
        if guess == item: 
            return mid
        elif guess > item: 
            high = mid - 1
        else: 
         low = mid + 1
    return None 

my_list = [1, 3, 5, 7, 9] 
print(binary_search(my_list, 3))
print(binary_search(my_list, -1))

# EXERCISES 🚩
# 1.1 Suppose you have a sorted list of 128 names, and you’re searching 
# through it using binary search. What’s the maximum number of 
# steps it would take?
# 1.2 Suppose you double the size of the list. What’s the maximum 
# number of steps now?

# 1.1 and 1.2
def count_steps(x=128):
   steps = 0

   while x > 1:
      x //= 2
      steps += 1

   return steps

print(count_steps())
print(count_steps(1000000000))
print(count_steps(256))

# Recap 🚩
# • Binary search is a lot faster than simple search as your array gets 
# bigger.
# • O(log n) is faster than O(n), and it gets a lot faster once the list of 
# items you’re searching through grows.
# • Algorithm speed isn’t measured in seconds.
# • Algorithm times are measured in terms of growth of an algorithm.
# • Algorithm times are written in big O notation.