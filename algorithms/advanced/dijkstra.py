# dijkstra's algorithm
# Time Complexity: O(E log V)
import heapq

def dijkstra(graph, start_node):
    """
    Calculates the shortest path distance from start_node to all other nodes.
    
    Args:
        graph (dict): Adjacency list with weighted edges (node -> list of [neighbor, weight]).
        start_node: The starting node.
        
    Returns:
        dict: A map of nodes to their shortest distance from the start node.
    """
    # Initialize distances to infinity and the start node to 0
    distances = {node: float('inf') for node in graph}
    distances[start_node] = 0
    
    # Priority queue stores tuples of (distance, node)
    priority_queue = [(0, start_node)]
    
    while priority_queue:
        # Extract the node with the minimum distance
        current_distance, current_node = heapq.heappop(priority_queue)
        
        # Ignore outdated entries in the priority queue
        if current_distance > distances[current_node]:
            continue
            
        # Check neighbors
        for neighbor, weight in graph.get(current_node, []):
            distance = current_distance + weight
            
            # Relaxation step: If a shorter path is found
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                heapq.heappush(priority_queue, (distance, neighbor))
                
    return distances

# Example Graph:
# graph = {'A': [['B', 1], ['C', 4]], 'B': [['C', 2], ['D', 5]], 'C': [['D', 1]], 'D': []}
# print(dijkstra(graph, 'A')) # Output: {'A': 0, 'B': 1, 'C': 3, 'D': 4} (A->B->C->D)