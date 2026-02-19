import itertools

def has_independent_set_fixed(edges, k):
    """
    Checks if a graph has an independent set of size k.
    An independent set is a set of vertices where no two vertices are adjacent.
    """
    # Extract all unique vertices from the graph
    vertices = set()
    for u, v in edges:
        vertices.add(u)
        vertices.add(v)
    vertices = list(vertices)

    # Iterate through all vertex combinations of size k
    for subset in itertools.combinations(vertices, k):
        is_independent = True
        
        # Check every pair of vertices (u, v) in the chosen subset
        for u, v in itertools.combinations(subset, 2):
            # If an edge exists between these two vertices, it's not an independent set
            if (u, v) in edges or (v, u) in edges:
                is_independent = False
                break
        
        # If we find a valid independent set, print it and return True
        if is_independent:
            print(f"Found Independent Set of size {k}: {subset}")
            return True
            
    print(f"No Independent Set of size {k} exists.")
    return False

# --- Example Execution and Demonstration ---

# Define a sample graph: A square (1-2, 2-3, 3-4, 4-1) with a diagonal (1-3)
# Vertices: {1, 2, 3, 4}
sample_edges = [(1, 2), (2, 3),(2,5), (3, 4), (4, 1), (1, 3)]

print("--- Testing Independent Set Algorithm ---")
print(f"Graph Edges: {sample_edges}")

# Test for size 2
# Expected: True (e.g., {2, 4} are not connected)
print("\nChecking for k=2:")
result_k2 = has_independent_set_fixed(sample_edges, 2)

# Test for size 3
# Expected: False (In this specific graph, any 3 vertices will have at least one edge)
print("\nChecking for k=3:")
result_k3 = has_independent_set_fixed(sample_edges, 3)