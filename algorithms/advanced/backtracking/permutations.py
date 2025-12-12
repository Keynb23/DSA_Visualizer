# permutations (backtracking)
# Time Complexity: O(n * n!)
def find_permutations(nums):
    """
    Finds all unique permutations of a list of numbers.
    """
    results = []
    
    def backtrack(current_permutation, remaining_elements):
        if not remaining_elements:
            # Base case: The permutation is complete
            results.append(list(current_permutation))
            return

        for i in range(len(remaining_elements)):
            # 1. Choose: Select the element at index i
            element = remaining_elements[i]
            
            # 2. Explore: Recurse with the chosen element added
            new_remaining = remaining_elements[:i] + remaining_elements[i+1:]
            current_permutation.append(element)
            
            backtrack(current_permutation, new_remaining)
            
            # 3. Unchoose (Backtrack): Remove the element for the next loop iteration
            current_permutation.pop()

    backtrack([], nums)
    return results

# Example usage:
# print(find_permutations([1, 2, 3])) 
# Output: [[1, 2, 3], [1, 3, 2], [2, 1, 3], [2, 3, 1], [3, 1, 2], [3, 2, 1]]