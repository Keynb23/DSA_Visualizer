# queue
# Enqueue/Dequeue: O(1)
from collections import deque

data_queue = deque()
data_queue.append(10) # Enqueue 10
data_queue.append(20) # Enqueue 20

print(f"Queue content: {list(data_queue)}") # Output: [10, 20]

first_out = data_queue.popleft() # Dequeue 10
print(f"Dequeued: {first_out}")