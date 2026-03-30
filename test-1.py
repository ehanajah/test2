import networkx as nx
import matplotlib.pyplot as plt
import heapq 
 
def dijkstra(graph: nx.Graph, start: str): 
    # Initialize distances and priority queue 
    distances = {node: float('inf') for node in graph} 
    distances[start] = 0 
    queue = [(0, start)]
 
    while queue: 
        current_distance, current_node = heapq.heappop(queue) 
 
        # Skip if we already found a shorter path 
        if current_distance > distances[current_node]: 
            continue 
 
        for neighbor, weight in graph[current_node].items(): 
            distance = current_distance + weight["weight"] 
            if distance < distances[neighbor]: 
                distances[neighbor] = distance 
                heapq.heappush(queue, (distance, neighbor)) 
 
    return distances

def shortest_path_dijkstra(graph, start, end):
    distances = dijkstra(graph, end)

    current = start
    path = [current]

    while current != end:
        next_node = None
        min_dist = float('inf')

        for neighbor in graph[current]:
            if distances[neighbor] < min_dist:
                min_dist = distances[neighbor]
                next_node = neighbor

        if next_node is None:
            return None

        if distances[next_node] >= distances[current]:
            return None

        path.append(next_node)
        current = next_node

    return path

def draw_graph(G: nx.Graph):
    """
    Helper untuk lihat graph
    """
    elarge = [(u, v) for (u, v, d) in G.edges(data=True) if d["weight"] > 0.5]
    esmall = [(u, v) for (u, v, d) in G.edges(data=True) if d["weight"] <= 0.5]

    pos = nx.spring_layout(G, seed=7)  # positions for all nodes - seed for reproducibility

    # nodes
    nx.draw_networkx_nodes(G, pos, node_size=700)

    # edges
    nx.draw_networkx_edges(G, pos, edgelist=elarge, width=2)
    nx.draw_networkx_edges(
        G, pos, edgelist=esmall, width=6, alpha=0.5, edge_color="b", style="dashed"
    )

    # node labels
    nx.draw_networkx_labels(G, pos, font_size=20, font_family="sans-serif")
    # edge weight labels
    edge_labels = nx.get_edge_attributes(G, "weight")
    nx.draw_networkx_edge_labels(G, pos, edge_labels)

    ax = plt.gca()
    ax.margins(0.08)
    plt.axis("off")
    plt.tight_layout()
    plt.show()

G = nx.Graph()

G.add_nodes_from(["A", "B", "C", "D", "E", "F"])
G.add_weighted_edges_from([
    ("A", "B", 4),
    ("A", "C", 2),
    ("B", "C", 5),
    ("B", "D", 10),
    ("C", "E", 3),
    ("D", "F", 11),
    ("E", "D", 4)
])

# draw_graph(G)

# Solusi menggunakan built-in method
print("========= Hasil Menggunakan Built-In Method =========")
weighted_path = nx.shortest_path(G, source="E", target="A", weight="weight")
print(weighted_path)

print("========= Hasil Menggunakan Fungsi Dijkstra =========")
print(shortest_path_dijkstra(G, "E", "A")) 