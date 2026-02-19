import itertools

def has_independent_set_fixed(edges, k):
    """
    Checks if a graph has an independent set of size k.
    An independent set is a set of vertices where no two vertices are adjacent.
    """
    # Extract all unique vertices from the graph
    # Note: This assumes all vertices have at least one incident edge.
    vertices = set()
    for u, v in edges:
        vertices.add(u)
        vertices.add(v)
    vertices = list(vertices)

    # Iterate through all vertex combinations of size k
    for subset in itertools.combinations(vertices, k):
        is_independent = True
        
        # Check every pair of vertices (u, v) in the subset
        for u, v in itertools.combinations(subset, 2):
            # If an edge exists between these two vertices, it is not an independent set
            if (u, v) in edges or (v, u) in edges:
                is_independent = False
                break
        
        if is_independent:
            return True
    return False