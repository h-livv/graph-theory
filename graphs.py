import numpy as np
import networkx as nx
import matplotlib.pyplot as plt

# Examples and theorems will be taken from Rosen - Discrete Mathematics and Its Applications, 7th Edition.


# ------------------------------------------------------------------------------------------------


# A graph can be represented as an adjacency matrix, where the rows and columns represent nodes, 
# and the values indicate the presence or absence of edges between nodes.

# Figure 1, A computer network:

A = np.array([
    #v1 v2 v3 v4 v5 v6 v7
    [0, 1, 1, 0, 0, 0, 0],
    [1, 0, 1, 0, 0, 0, 0],
    [1, 1, 0, 1, 0, 0, 0],
    [0, 0, 1, 0, 1, 1, 1],
    [0, 0, 0, 1, 0, 1, 0],
    [0, 0, 0, 1, 1, 0, 1],
    [0, 0, 0, 1, 0, 1, 0]
    ])


'''graph = nx.from_numpy_array(A)
labels = {node: node + 1 for node in graph.nodes}

nx.draw(graph, labels=labels, with_labels=True, node_color="lightblue")
plt.show()
'''

# ------------------------------------------------------------------------------------------------


# Theorem 1 - handshaking theorem: In any undirected graph, the sum of the degrees of all vertices is equal to twice the number of edges.

# For graph A, the degree of a vertex is the sum of its corresponding row (or column) in the adjacency matrix.

degrees = np.sum(A, axis=0)
degrees_sum = np.sum(degrees)

print("Degrees of vertices:", degrees)
print("Sum of degrees:", degrees_sum)

# Number of edges is number of connections between two vertices.
# In graph A, that is the total connections (number of 1s) in the adjacency matrix,
# but only the upper/lower triangle of the matrix should be counted to avoid double counting.

num_edges = np.sum(np.triu(A))
print("Number of edges:", num_edges)

# We then verify the handshaking theorem:
if degrees_sum == 2 * num_edges:
    print("Handshaking theorem verified: Sum of degrees equals twice the number of edges.")


# ------------------------------------------------------------------------------------------------


# Kn graphs (Figure 3, Complete Graphs):

def complete_graph(n):
    A = np.zeros((n, n), dtype=int)
    for i in range(n):
        for j in range(n):
            if i != j:
                A[i][j] = 1
    return A

for i in range(1, 7):
    A_kn = complete_graph(i)
    graph_kn = nx.from_numpy_array(A_kn)
    labels_kn = {node: node + 1 for node in graph_kn.nodes}
    
    plt.figure()
    nx.draw(graph_kn, labels=labels_kn, with_labels=True, node_color="lightgreen")
    plt.title(f"Complete Graph K{i}")
    plt.show()


# ------------------------------------------------------------------------------------------------



# Cycles (Figure 4, Cycle Graphs):

def cycle_graph(n):
    if n < 3:
        raise ValueError("A cycle graph must have at least 3 vertices.")

    A = np.zeros((n, n), dtype=int)
    for i in range(n):
        j = (i + 1) % n
        A[i, j] = 1
        A[j, i] = 1

    return A

for i in range(3, 7):
    A_kn = cycle_graph(i)
    graph_kn = nx.from_numpy_array(A_kn)
    labels_kn = {node: node + 1 for node in graph_kn.nodes}
    angles = np.linspace(0, 2 * np.pi, i, endpoint=False)
    positions = {
        node: (np.cos(angle), np.sin(angle))
        for node, angle in enumerate(angles)
    }
    
    plt.figure()
    nx.draw(graph_kn, pos=positions, labels=labels_kn, with_labels=True, node_color="lightgreen")
    plt.title(f"Cycle Graph C{i}")
    plt.show()



# ------------------------------------------------------------------------------------------------


# Wheels (Figure 5, Wheel Graphs):

def wheel_graph(n):
    if n < 3:
        raise ValueError("A wheel graph must have a rim with at least 3 vertices.")

    A = np.zeros((n + 1, n + 1), dtype=int)
    A[:n, :n] = cycle_graph(n)
    A[n, :n] = 1
    A[:n, n] = 1

    return A

for i in range(3, 7):
    A_kn = wheel_graph(i)
    graph_kn = nx.from_numpy_array(A_kn)
    labels_kn = {node: node + 1 for node in graph_kn.nodes}
    angles = np.linspace(0, 2 * np.pi, i, endpoint=False)
    positions = {
        node: (np.cos(angle), np.sin(angle))
        for node, angle in enumerate(angles)
    }
    positions[i] = (0, 0)
    
    plt.figure()
    nx.draw(graph_kn, pos=positions, labels=labels_kn, with_labels=True, node_color="lightgreen")
    plt.title(f"Wheel Graph W{i}")
    plt.show()



# ------------------------------------------------------------------------------------------------
