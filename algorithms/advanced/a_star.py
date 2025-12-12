# a* search algorithm
# Time Complexity: O(E log V)
import heapq

def a_star_search(graph, start, goal, heuristic):
    """
    Finds the shortest path from start to goal using A* search.
    
    Args:
        graph (dict): Weighted graph (node -> list of [neighbor, weight]).
        start, goal: Start and goal nodes.
        heuristic (func): Function h(node) -> estimated cost to goal.
    """
    # g_score: actual cost from start to node
    g_score = {node: float('inf') for node in graph}
    g_score[start] = 0
    
    # f_score: estimated total cost (g_score + heuristic)
    f_score = {node: float('inf') for node in graph}
    f_score[start] = heuristic(start, goal)
    
    # Priority queue stores tuples of (f_score, node)
    open_set = [(f_score[start], start)]
    
    while open_set:
        _, current_node = heapq.heappop(open_set)
        
        if current_node == goal:
            return g_score[goal] # Path found!
        
        for neighbor, weight in graph.get(current_node, []):
            tentative_g_score = g_score[current_node] + weight
            
            if tentative_g_score < g_score[neighbor]:
                # This path to neighbor is better. Record it.
                g_score[neighbor] = tentative_g_score
                f_score[neighbor] = tentative_g_score + heuristic(neighbor, goal)
                heapq.heappush(open_set, (f_score[neighbor], neighbor))
                
    return float('inf') # Goal unreachable
    
# Conceptual Heuristic (Manhattan distance for grid, or a simple zero heuristic)
# def heuristic(node, goal):
#     # Implement distance estimation here
#     return 0 # A zero heuristic makes A* equivalent to Dijkstra's