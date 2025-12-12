# binary search
# O(log n)
def binary_search(arr, target):
    """
    Searches for a target value in a SORTED array using the divide-and-conquer approach.
    
    Args:
        arr (list): The sorted list to search within.
        target: The value to search for.
        
    Returns:
        int: The index of the target if found, otherwise -1.
    """
    low = 0
    high = len(arr) - 1
    
    while low <= high:
        mid = (low + high) // 2 # Calculate the middle index
        
        # Check if target is present at mid
        if arr[mid] == target:
            return mid
        
        # If target is greater, ignore the left half
        elif arr[mid] < target:
            low = mid + 1
            
        # If target is smaller, ignore the right half
        else:
            high = mid - 1
            
    return -1 # Target not found

# Example usage:
# print(binary_search([2, 4, 6, 8, 10], 8)) # Output: 3