# linked list (conceptual Node class)
# Insertion at head: O(1)
class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

# Create a simple list: 1 -> 2 -> 3
head = Node(1)
head.next = Node(2)
head.next.next = Node(3)