# Graph Analysis with NetworkX

PageRank calculations and social network analysis on the Facebook ego-network subset `698` from SNAP.

## Tasks Covered

1. **Manual PageRank (Task 4.1)**
   - 3-node directed graph with self-loops
   - Computed for \(\beta = 0.8\) (`PR = 1.0` each) and no taxation \(\beta = 1.0\) (`1/3` each)
2. **Facebook Ego-Network 698 (Task 4.2)**
   - Basic stats: nodes, edges, average degree, clustering coefficient
   - Node importance: Degree vs. PageRank
   - Community detection: Greedy modularity maximization (5 communities, modularity \(\approx 0.5353\))

## Files

- `pagerank_manual.py` — Task 4.1 manual calculation
- `network_analysis.py` — Task 4.2 graph stats, centrality, and community detection
- `data/` — `698.edges`, `698.feat`, `698.egofeat`, `698.featnames`, `readme-Ego.txt`
- `assets/facebook_698_communities.png` — community visualization

## Datasets

Facebook ego-network subset `698` from [SNAP](https://snap.stanford.edu/data/egonets-Facebook.html):
- `698.edges`: undirected edges in the ego network
- `698.feat`: binary feature vectors for nodes
- `698.egofeat`: binary feature vector for the ego user
- `698.featnames`: anonymized feature dimension names
- `readme-Ego.txt`: dataset description

## Run

```bash
pip install -r requirements.txt
python pagerank_manual.py
python network_analysis.py