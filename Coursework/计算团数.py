import itertools

def has_clique(edges, k):
    """
    Checks if a graph has a clique of size k.
    A clique is a subset of vertices where every two distinct vertices are adjacent.
    """
    # 1. Extract all unique vertices from the edge list
    vertices = set()
    for u, v in edges:
        vertices.add(u)
        vertices.add(v)
    vertices = list(vertices)

    # 2. Iterate through all possible vertex combinations of size k
    for subset in itertools.combinations(vertices, k):
        is_clique = True
        
        # 3. Check every pair of vertices (u, v) in the subset
        for u, v in itertools.combinations(subset, 2):
            # If an edge is MISSING between any two vertices, it is not a clique
            if (u, v) not in edges and (v, u) not in edges:
                is_clique = False
                break
        
        # 4. If all pairs have connecting edges, we found a clique
        if is_clique:
            return True
            
    return False