# binary tree (Node class)
class BinaryTreeNode:
    def __init__(self, value):
        self.value = value
        self.left = None  # Pointer to the left child (None if no child)
        self.right = None # Pointer to the right child (None if no child)
        
# Example Structure (A simple, unbalanced tree)
#     1
#    / \
#   2   3
#  /
# 4
root = BinaryTreeNode(1)
root.left = BinaryTreeNode(2)
root.right = BinaryTreeNode(3)
root.left.left = BinaryTreeNode(4)