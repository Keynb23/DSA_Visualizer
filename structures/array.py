# array (list)
# Access: O(1)
data_array = [10, 20, 30, 40]

# Accessing an element by index
print(f"Element at index 2: {data_array[2]}") # Output: 30

# O(n) operation (inserting at the beginning shifts all elements)
data_array.insert(0, 5)