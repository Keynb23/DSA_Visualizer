# subsets (backtracking/recursion)
# Time Complexity: O(n * 2^n)
def find_subsets(nums):
    """
    Finds all possible subsets of a list of numbers.
    """
    results = []
    
    def backtrack(index, current_subset):
        # Base case: Add the current subset regardless of index
        results.append(list(current_subset))
        
        for i in range(index, len(nums)):
            # 1. Choose: Include the element
            current_subset.append(nums[i])
            
            # 2. Explore: Recurse with the next index
            backtrack(i + 1, current_subset)
            
            # 3. Unchoose (Backtrack): Exclude the element for subsequent calls
            current_subset.pop()

    backtrack(0, [])
    return results

# Example usage:
# print(find_subsets([1, 2, 3]))
# Output: [[], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3]]