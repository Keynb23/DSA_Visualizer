# breadth-first search (BFS)
# O(V + E)
from collections import deque

def bfs(graph, start_node):
    """
    Performs a Breadth-First Search (BFS) traversal starting from a given node.
    
    Args:
        graph (dict): Adjacency list representation of the graph.
        start_node: The node to begin the traversal from.
        
    Returns:
        list: A list of nodes in the order they were visited.
    """
    visited = set()
    queue = deque([start_node])
    traversal_order = []
    
    # Start the traversal process
    while queue:
        # Dequeue the first node
        current_node = queue.popleft() 
        
        if current_node not in visited:
            visited.add(current_node)
            traversal_order.append(current_node)
            
            # Enqueue all unvisited neighbors
            # The .get([], []) handles nodes that might not have an entry (i.e., isolated nodes)
            for neighbor in graph.get(current_node, []):
                if neighbor not in visited:
                    queue.append(neighbor)
                    
    return traversal_order

# Example graph:
# graph = {
#     'A': ['B', 'C'],
#     'B': ['D', 'E'],
#     'C': ['F'],
#     'D': [],
#     'E': ['F'],
#     'F': []
# }
# print(bfs(graph, 'A')) # Output: ['A', 'B', 'C', 'D', 'E', 'F']