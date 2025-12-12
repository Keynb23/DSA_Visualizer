# hash set (set)
# Lookup/Insertion/Deletion: O(1) average
data_set = {10, 20, 30}

# O(1) membership check
print(f"Is 20 in the set? {20 in data_set}")  # Output: True

data_set.add(40) # Add a new unique element
data_set.add(20) # Adding 20 again does nothing
print(f"Set after adds: {data_set}")