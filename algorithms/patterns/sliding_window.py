# sliding window pattern
# O(n)
def sliding_window_max_sum(arr, k):
    """
    Finds the maximum sum of a contiguous subarray of size k.
    
    Args:
        arr (list): The input list.
        k (int): The fixed size of the window.
        
    Returns:
        int: The maximum sum found.
    """
    n = len(arr)
    if n < k:
        return 0
        
    # Calculate the sum of the first window
    current_sum = sum(arr[:k])
    max_sum = current_sum
    
    # Slide the window from the start of the array to the end
    for i in range(k, n):
        # 1. Add the new element (arr[i])
        # 2. Subtract the element leaving the window (arr[i - k])
        current_sum = current_sum + arr[i] - arr[i - k]
        
        # Update the maximum sum found so far
        max_sum = max(max_sum, current_sum)
        
    return max_sum

# Example usage:
# print(sliding_window_max_sum([4, 2, 1, 7, 8, 1, 2, 8, 1, 0], 3)) # Output: 17 (from [1, 7, 8])