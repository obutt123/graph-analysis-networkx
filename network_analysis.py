"""Facebook ego-network (698) analysis: stats, degree, PageRank, communities."""

import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import networkx as nx
from networkx.algorithms import community

DATA_EDGES = "data/698.edges"
ASSET_DIR = "assets"
os.makedirs(ASSET_DIR, exist_ok=True)


def main():
    G = nx.read_edgelist(DATA_EDGES)

    num_nodes = G.number_of_nodes()
    num_edges = G.number_of_edges()
    avg_degree = 2 * num_edges / num_nodes
    clustering = nx.average_clustering(G)

    print("Nodes:", num_nodes)
    print("Edges:", num_edges)
    print(f"Average degree: {avg_degree:.4f}")
    print(f"Average clustering coefficient: {clustering:.4f}")

    degree_dict = dict(G.degree())
    pagerank_dict = nx.pagerank(G)

    top_degree = sorted(degree_dict.items(), key=lambda x: x[1], reverse=True)[:5]
    top_pagerank = sorted(pagerank_dict.items(), key=lambda x: x[1], reverse=True)[:5]

    print("\nTop 5 by Degree:")
    for node, deg in top_degree:
        print(f"  Node {node}: degree = {deg}")

    print("\nTop 5 by PageRank:")
    for node, pr in top_pagerank:
        print(f"  Node {node}: PageRank = {pr:.4f}")

    # Community detection
    communities = community.greedy_modularity_communities(G)
    modularity = community.modularity(G, communities)

    print(f"\nNumber of communities: {len(communities)}")
    for i, comm in enumerate(communities, 1):
        print(f"  Community {i} size: {len(comm)}")
    print(f"Modularity score: {modularity:.4f}")

    # Plot communities
    pos = nx.spring_layout(G, seed=42)
    cmap = plt.cm.get_cmap("tab10", len(communities))

    plt.figure(figsize=(10, 10))
    for i, comm in enumerate(communities):
        nx.draw_networkx_nodes(
            G, pos, nodelist=list(comm), node_color=[cmap(i)], node_size=500, label=f"Group {i+1}"
        )
    nx.draw_networkx_edges(G, pos, alpha=0.3)
    nx.draw_networkx_labels(G, pos, font_size=8)
    plt.title("Facebook Network (Subset 698) — Communities")
    plt.legend()
    plt.axis("off")
    plt.tight_layout()
    plt.savefig(os.path.join(ASSET_DIR, "facebook_698_communities.png"), dpi=150)
    plt.close()


if __name__ == "__main__":
    main()