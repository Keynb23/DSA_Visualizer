# depth-first search (DFS)
# O(V + E)
def dfs(graph, start_node):
    """
    Performs a Depth-First Search (DFS) traversal starting from a given node.
    
    Args:
        graph (dict): Adjacency list representation of the graph.
        start_node: The node to begin the traversal from.
        
    Returns:
        list: A list of nodes in the order they were visited.
    """
    visited = set()
    stack = [start_node] # Use a list as a stack
    traversal_order = []
    
    # Start the traversal process
    while stack:
        # Pop the last node (LIFO behavior)
        current_node = stack.pop()
        
        if current_node not in visited:
            visited.add(current_node)
            traversal_order.append(current_node)
            
            # Push all unvisited neighbors onto the stack
            # Neighbors are often pushed in reverse order to explore them in a consistent order
            for neighbor in reversed(graph.get(current_node, [])):
                if neighbor not in visited:
                    stack.append(neighbor)
                    
    return traversal_order

# Example graph (same as BFS):
# graph = {
#     'A': ['B', 'C'],
#     'B': ['D', 'E'],
#     'C': ['F'],
#     'D': [],
#     'E': ['F'],
#     'F': []
# }
# print(dfs(graph, 'A')) # Output: ['A', 'C', 'F', 'B', 'E', 'D'] (The order can vary slightly based on neighbor order)