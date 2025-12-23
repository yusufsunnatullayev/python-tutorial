######### BALANCED TREES, (BST) 🚩 ##########

#  Binary trees are a type of tree.
# • In binary trees, each node has, at most, two children.
# Chapter 8 I balanced trees 158
# • BSTs are a type of binary tree where all the values in the left subtree 
# are smaller than the node, and all the values in the right are greater 
# than the node.
# • BSTs can give great performance if we can guarantee their height will 
# be O(log n).
# • AVL trees are self-balancing BSTs, guaranteeing their height will be 
# O(log n).
# • AVL trees balance themselves through rotations.

# At the start of this chapter, we were looking for a data 
# structure that offered both fast searches and fast inserts. 
# We have found our magic data structure: it’s a balanced BST!

# Recap 🚩
# • Balanced binary search trees (BSTs) offer the same Big O search 
# performance as arrays with better insertion performance.
# • The height of a tree affects its performance.
# • AVL trees are a popular type of balanced BST. Like most balanced 
# trees, AVL trees balance themselves through rotation.
# • B-trees are generalized BSTs, where each node can have multiple keys 
# and multiple child nodes.
# • Seek time is like travel time to a grocery store. B-trees try to minimize 
# seek time by reading more data in one go.