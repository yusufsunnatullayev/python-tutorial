######### BREADTH-FIRST SEARCH 🚩 ##########

from collections import deque

graph = {}
graph["you"] = ["alice", "bob", "claire"]
graph["bob"] = ["anuj", "peggy"]
graph["alice"] = ["peggy"]
graph["claire"] = ["thom", "jonny"]
graph["anuj"] = []
graph["peggy"] = []
graph["thom"] = []
graph["jonny"] = []

def person_is_seller(name):
    return name[-1] == 'm'

def search(name):
    search_queue = deque()
    search_queue += graph[name]
    searched = set()

    while search_queue:
        person = search_queue.popleft()
        if person not in searched:
            if person_is_seller(person):
                print(person + " is a mango seller!")
                return True
            else:
                search_queue += graph[person]
                searched.add(person)

    return False

search("you")


# Recap 🚩
# • Breadth-first search tells you if there’s a path from A to B.
# • If there’s a path, breadth-first search will find the shortest path.
# • If you have a problem like “find the shortest X,” try modeling your 
# problem as a graph and use breadth-first search to solve it.
# • A directed graph has arrows, and the relationship follows the 
# direction of the arrow (rama → adit means “rama owes adit money”).
# • Undirected graphs don’t have arrows, and the relationship goes both 
# ways (ross — rachel means “ross dated rachel and rachel dated ross”).
# • Queues are FIFO (first in, first out).
# • Stacks are LIFO (last in, first out).
# • You need to check people in the order they were added to the search 
# list, so the search list needs to be a queue. Otherwise, you won’t get 
# the shortest path.
# • Once you check someone, make sure you don’t check them again. 
# Otherwise, you might end up in an infinite loop