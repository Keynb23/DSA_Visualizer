# hash map pattern
# O(n)
def hash_map_first_non_repeating(s):
    """
    Finds the index of the first non-repeating character in a string.
    
    Args:
        s (str): The input string.
        
    Returns:
        int: The index of the first non-repeating character, or -1 if none exists.
    """
    # 1. Build a frequency map
    char_freq = {}
    for char in s:
        char_freq[char] = char_freq.get(char, 0) + 1
        
    # 2. Iterate through the string again to find the first character with count 1
    for i, char in enumerate(s):
        if char_freq[char] == 1:
            return i
            
    return -1

# Example usage:
# print(hash_map_first_non_repeating("leetcode")) # Output: 0 ('l')
# print(hash_map_first_non_repeating("aabb"))     # Output: -1