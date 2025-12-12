# avl tree (Node class)
# Operations (Search, Insert, Delete): O(log n)
class AVLNode:
    def __init__(self, value):
        self.value = value
        self.left = None
        self.right = None
        self.height = 1 # Tracks the height of the node's subtree (crucial for balancing)

# AVL trees require complex methods for:
# 1. Getting the height and balance factor of a node.
# 2. Performing Left Rotation (RR case)
# 3. Performing Right Rotation (LL case)
# 4. Performing Left-Right Rotation (LR case)
# 5. Performing Right-Left Rotation (RL case)

# --- Conceptual Insertion Method Sketch ---
# def insert(root, key):
#     # 1. Standard BST insertion...
#     # 2. Update height of the current node...
#     # 3. Get the balance factor...
#     # 4. If unbalanced, perform rotations:
#     #    if balance_factor > 1 (Left Heavy):
#     #        if key < root.left.value (LL Case): return right_rotate(root)
#     #        if key > root.left.value (LR Case): 
#     #            root.left = left_rotate(root.left)
#     #            return right_rotate(root)
#     #    if balance_factor < -1 (Right Heavy):
#     #        # ... perform rotations for RR and RL cases
#     # 5. return root