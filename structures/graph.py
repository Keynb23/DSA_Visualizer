# graph (adjacency list)
# Space Complexity: O(V + E)
graph = {
    'A': ['B', 'C'], # Edges from A to B and A to C
    'B': ['D'],
    'C': ['E'],
    'D': ['C'],
    'E': [],
}
print(f"Neighbors of A: {graph['A']}")