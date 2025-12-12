# union-find (disjoint set union - DSU)
# Time Complexity: O(alpha(n)) for Find and Union (nearly O(1))
class UnionFind:
    def __init__(self, n):
        # parent array: parent[i] is the parent of i. If parent[i] == i, i is the root.
        self.parent = list(range(n))
        # size array: size[i] is the size of the set rooted at i. Used for Union by Size.
        self.size = [1] * n

    def find(self, i):
        """Finds the root/representative of the set containing i (with Path Compression)."""
        if self.parent[i] == i:
            return i
        
        # Path Compression: Set the parent of i directly to the root
        self.parent[i] = self.find(self.parent[i])
        return self.parent[i]

    def union(self, i, j):
        """Unites the sets containing i and j (with Union by Size)."""
        root_i = self.find(i)
        root_j = self.find(j)

        if root_i != root_j:
            # Union by Size: Attach the smaller tree to the root of the larger tree
            if self.size[root_i] < self.size[root_j]:
                self.parent[root_i] = root_j
                self.size[root_j] += self.size[root_i]
            else:
                self.parent[root_j] = root_i
                self.size[root_i] += self.size[root_j]
            return True # Union successful
        return False # Already in the same set

# Example usage:
# uf = UnionFind(5) # Elements 0, 1, 2, 3, 4
# uf.union(0, 1)  # Set {0, 1}
# uf.union(2, 3)  # Set {2, 3}
# uf.union(0, 3)  # Set {0, 1, 2, 3}
# print(uf.find(4) == uf.find(1)) # Output: False (4 is separate)