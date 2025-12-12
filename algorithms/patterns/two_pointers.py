# two pointers pattern
# O(n) (Requires a sorted array)
def two_pointers_sum(arr, target):
    """
    Finds a pair of indices [l, r] in a SORTED array that sums to the target.
    
    Args:
        arr (list): A sorted list of numbers.
        target (int): The target sum.
        
    Returns:
        list: [l, r] indices if found, otherwise None.
    """
    left = 0
    right = len(arr) - 1
    
    while left < right:
        current_sum = arr[left] + arr[right]
        
        if current_sum == target:
            return [left, right]
        elif current_sum < target:
            # Need a larger sum, move left pointer right
            left += 1
        else: # current_sum > target
            # Need a smaller sum, move right pointer left
            right -= 1
            
    return None

# Example usage:
# print(two_pointers_sum([1, 2, 3, 4, 6], 10)) # Output: None
# print(two_pointers_sum([1, 2, 3, 4, 6], 5))  # Output: [1, 3] (2 + 4)