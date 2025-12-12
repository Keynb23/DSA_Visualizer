# stack
# Push/Pop: O(1)
data_stack = []

data_stack.append(10) # Push 10
data_stack.append(20) # Push 20

print(f"Stack content: {data_stack}") # Output: [10, 20]

last_in = data_stack.pop() # Pop 20
print(f"Popped: {last_in}")