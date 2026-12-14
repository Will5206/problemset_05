from collections import deque
from heapq import heappush, heappop 

def shortest_shortest_path(graph, source):
    """
    Params: 
      graph.....a graph represented as a dict where each key is a vertex
                and the value is a set of (vertex, weight) tuples (as in the test case)
      source....the source node
      
    Returns:
      a dict where each key is a vertex and the value is a tuple of
      (shortest path weight, shortest path number of edges). See test case for example.
    """






    result = {}
    frontier = [(0,0, source)]#(path weight,num edges,vertex)
    
    while frontier:

        
        weight,edges,v = heappop(frontier)

        if v in result:
            continue
        result[v] =(weight, edges)



        for nbr,w in graph[v]:
            
            if nbr not in result:
                heappush(frontier, (weight + w, edges + 1, nbr))
    
    
    return result
    
