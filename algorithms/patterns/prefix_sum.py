# prefix sum pattern
# O(n) for pre-computation, O(1) for query
class PrefixSum:
    """
    A class to demonstrate the Prefix Sum pattern for efficient range sum queries.
    """
    def __init__(self, nums):
        """
        Pre-computes the prefix sum array.
        prefix_sum[i] stores the sum of nums[0] + ... + nums[i-1].
        """
        self.prefix_sum = [0] * (len(nums) + 1)
        current_sum = 0
        for i, num in enumerate(nums):
            current_sum += num
            self.prefix_sum[i + 1] = current_sum
            
    def range_sum(self, start_index, end_index):
        """
        Calculates the sum of nums[start_index] to nums[end_index] (inclusive).
        
        Sum(i..j) = PrefixSum[j + 1] - PrefixSum[i]
        """
        # Note: Assumes 0 <= start_index <= end_index < len(nums)
        return self.prefix_sum[end_index + 1] - self.prefix_sum[start_index]

# Example usage:
# arr = [1, 2, 3, 4, 5]
# ps_obj = PrefixSum(arr)
# print(ps_obj.prefix_sum)           # Output: [0, 1, 3, 6, 10, 15]
# print(ps_obj.range_sum(1, 3))      # Sum of [2, 3, 4] = 9
# print(ps_obj.range_sum(0, 4))      # Sum of [1, 2, 3, 4, 5] = 15