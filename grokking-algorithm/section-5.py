######### HASH TABLES 🚩 ##########

# Recap
# • You’ll almost never have to implement a hash table yourself. The 
# programming language you use should provide an implementation 
# for you. You can use Python’s hash tables and assume that you’ll get 
# the average-case performance: constant time.
# • Hash tables are a powerful data structure because they’re so fast and 
# they let you model data in a different way. You might soon find that 
# you’re using them all the time.
# • You can make a hash table by combining a hash function with 
# an array.
# • Collisions are bad. You need a hash function that minimizes 
# collisions.
# • Hash tables have really fast search, insert, and delete.
# • Hash tables are good for modeling relationships from one item to 
# another item.
# • Once your load factor is greater than 0.7, it’s time to resize your 
# hash table.
# • Hash tables are used for caching data (for example, with 
# a web server).
# • Hash tables are great for catching duplicates.

def isSubset(a, b):
    m, n = len(a), len(b)

    print(m, n)
    
    for i in range(n):
        found = False
        for j in range(m):
            if b[i] == a[j]:
                found = True
                a[j] = -1  # mark as visited
                break
        if not found:
            return False
    return True

if __name__ == '__main__':
    a = [11, 1, 13, 21, 3, 7]
    b = [11, 3, 7, 1]
    
    if isSubset(a, b):
        print("true")
    else:
        print("false")