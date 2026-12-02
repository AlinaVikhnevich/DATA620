import networkx as nx
from pathlib import Path

# File path
HERE = Path(__file__).resolve().parent
file_path = HERE / "wiki-Vote.txt"

# Create directed graph
G = nx.DiGraph()

# Read first 5,000 edges
with open(file_path, "r") as f:
    edge_count = 0
    for line in f:
        if line.startswith("#"):
            continue

        parts = line.strip().split()
        if len(parts) == 2:
            source, target = parts
            G.add_edge(source, target)
            edge_count += 1

        if edge_count >= 5000:
            break

print("Graph loaded successfully.")
print("Number of nodes:", G.number_of_nodes())
print("Number of edges:", G.number_of_edges())
print("Is directed:", G.is_directed())

# ---- Diameter (on undirected version of the largest weakly connected component) ----
lwcc_nodes = max(nx.weakly_connected_components(G), key=len)
G_lwcc = G.subgraph(lwcc_nodes).copy()

G_lwcc_undirected = G_lwcc.to_undirected()

diameter = nx.diameter(G_lwcc_undirected)
avg_path_len = nx.average_shortest_path_length(G_lwcc_undirected)

print("\nLargest weakly connected component (LWCC):")
print("LWCC nodes:", G_lwcc.number_of_nodes())
print("LWCC edges:", G_lwcc.number_of_edges())
print("\nDistance metrics (undirected LWCC):")
print("Diameter:", diameter)
print("Average shortest path length:", round(avg_path_len, 4))

# ---- Additional metric: PageRank (directed LWCC) ----
pagerank_scores = nx.pagerank(G_lwcc, alpha=0.85)

top10 = sorted(pagerank_scores.items(), key=lambda x: x[1], reverse=True)[:10]
print("\nTop 10 nodes by PageRank (directed LWCC):")
for node, score in top10:
    print(node, round(score, 6))

# ---- Export for Gephi (GraphML) ----
out_path = HERE / "wikiVote_5000edges_LWCC.graphml"
nx.write_graphml(G_lwcc, out_path)

print("\nSaved Gephi file to:", out_path)
