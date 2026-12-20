import numpy as np

'''The simple graphs G1 = (V1, E1) and G2 = (V2, E2) are isomorphic if there exists a one-
to-one and onto function f from V1 to V2 with the property that a and b are adjacent in G1 if
and only if f (a) and f (b) are adjacent in G2, for all a and b in V1. Such a function f is called
an isomorphism.∗ Two simple graphs that are not isomorphic are called nonisomorphic.'''


def check_isomorphism(A1, A2):
    # Check if the two adjacency matrices have the same shape
    if A1.shape != A2.shape:
        return False

    # Check if the two adjacency matrices have the same number of edges
    if np.sum(A1) != np.sum(A2):
        return False

    # Check if the two adjacency matrices have the same degree sequence
    degree_sequence_1 = np.sum(A1, axis=0)
    degree_sequence_2 = np.sum(A2, axis=0)
    if not np.array_equal(np.sort(degree_sequence_1), np.sort(degree_sequence_2)):
        return False


def backtrack_isomorphism(A1, A2):
    n = A1.shape[0]
    mapping = [-1] * n  # Initialize mapping with -1 (no mapping)
    used = [False] * n # Track which vertices in A2 have been used in the mapping
    checks = 0

    def is_valid_mapping(v1, v2):
        nonlocal checks
        # Check if the mapping is valid by comparing adjacency
        for i in range(n):
            if mapping[i] != -1:  # If vertex i in A1 is already mapped
                checks += 1
                if A1[v1][i] != A2[v2][mapping[i]]:
                    return False
        return True

    def backtrack(v1):
        if v1 == n:  # All vertices in A1 have been mapped
            return True

        for v2 in range(n):
            if not used[v2] and is_valid_mapping(v1, v2):
                mapping[v1] = v2
                used[v2] = True

                if backtrack(v1 + 1):
                    return True

                # Backtrack
                mapping[v1] = -1
                used[v2] = False

        return False

    return backtrack(0), mapping, checks

print("Checking isomorphism between two graphs.")

# Non-isomorphic example: C80 versus two disjoint copies of C40.
'''def cycle_adjacency_matrix(n):
    A = np.zeros((n, n), dtype=int)
    for vertex in range(n):
        neighbor = (vertex + 1) % n
        A[vertex, neighbor] = 1
        A[neighbor, vertex] = 1
    return A

n = 80
A1 = cycle_adjacency_matrix(n)
A2 = np.zeros((n, n), dtype=int)
half = n // 2
A2[:half, :half] = cycle_adjacency_matrix(half)
A2[half:, half:] = cycle_adjacency_matrix(half)'''

# Compare a seeded random graph with a relabeled copy of itself.
n = 40
rng = np.random.default_rng(42)
upper_triangle = np.triu((rng.random((n, n)) < 0.5).astype(int), k=1)
A1 = upper_triangle + upper_triangle.T
permutation = rng.permutation(n)
A2 = A1[permutation][:, permutation]

print("Checking basic conditions:")

if check_isomorphism(A1, A2) is False:
    print("The basic conditions for isomorphism are not satisfied.")
elif check_isomorphism(A1, A2) is None:
    print("Inconclusive: The basic conditions for isomorphism are satisfied, but further checks are needed.")
    print("Backtracking...")
    is_isomorphic, mapping, checks = backtrack_isomorphism(A1, A2)
    print(f"Are the graphs isomorphic? {is_isomorphic}")
    if is_isomorphic:
        print(f"Isomorphism mapping: {mapping}")
    else:
        print("No isomorphism exists.")
    print(f"Adjacency comparisons: {checks}")
