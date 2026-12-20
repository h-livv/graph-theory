import numpy as np
import networkx as nx
import matplotlib.pyplot as plt

# Bipartite Graphs
# A simple graph G is called bipartite if its vertex set V can be partitioned into two disjoint
#sets V1 and V2 such that every edge in the graph connects a vertex in V1 and a vertex in V2
#(so that no edge in G connects either two vertices in V1 or two vertices in V2). When this
#condition holds, we call the pair (V1, V2) a bipartition of the vertex set V of G.

#Textbook Example 11, figure 8 (is bipartite)
G = np.array([
    [0, 0, 1, 0, 1, 1, 1],
    [0, 0, 1, 0, 1, 1, 0],
    [1, 1, 0, 1, 0, 0, 0],
    [0, 0, 1, 0, 1, 1, 1],
    [1, 1, 0, 1, 0, 0, 0],
    [1, 1, 0, 1, 0, 0, 0],
    [1, 0, 0, 1, 0, 0, 0]
])

#Textbook Example 11, figure 8 (is not bipartite)
H = np.array([
    [0, 1, 0, 0, 1, 1],
    [1, 0, 1, 1, 1, 1],
    [0, 1, 0, 1, 0, 1],
    [0, 1, 1, 0, 1, 1],
    [1, 1, 0, 1, 0, 1],
    [1, 1, 1, 1, 1, 0],
])

# ---------------------------------------------------------------------------------------------------



# Theorem 4 - A simple graph is bipartite if and only if it is possible to assign one of two different colors to
# each vertex of the graph so that no two adjacent vertices are assigned the same color.

def check_bipartite(A):
    n = A.shape[0]
    colors = [-1] * n  # -1 indicates no color assigned
    colors[0] = 0  # Assign first color to the first vertex

    for i in range(n):
        for j in range(n):
            if A[i][j] == 1 and colors[j] == -1:
                colors[j] = 1 - colors[i]  # Assign opposite color to adjacent vertex
            elif A[i][j] == 1 and colors[j] == colors[i]:
                return False, []  # Not bipartite if adjacent vertices have the same color

    return True, colors

print("Checking if G is bipartite:")
is_bipartite, colors = check_bipartite(G)
if is_bipartite:
    print("The graph is bipartite.")
    print("Vertex colors:", colors)
else:
    print("The graph is not bipartite.")

print("Checking if H is bipartite:")
is_bipartite, colors = check_bipartite(H)
if is_bipartite:
    print("The graph is bipartite.")
    print("Vertex colors:", colors)
else:
    print("The graph is not bipartite.")
    
'''graph = nx.from_numpy_array(G)
labels = {node: node + 1 for node in graph.nodes}

nx.draw(graph, labels=labels, with_labels=True, node_color="lightblue")
plt.show()
'''


# --------------------------------------------------------------------------------------


