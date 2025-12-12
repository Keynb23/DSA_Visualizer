# linear search
# O(n)
def linear_search(arr, target):
    """
    Searches for a target value in an array by checking each element sequentially.
    
    Args:
        arr (list): The list to search within.
        target: The value to search for.
        
    Returns:
        int: The index of the target if found, otherwise -1.
    """
    n = len(arr)
    for i in range(n):
        if arr[i] == target:
            return i  # Target found at index i
    
    return -1 # Target not found

# Example usage:
# print(linear_search([4, 2, 7, 1, 9], 7)) # Output: 2