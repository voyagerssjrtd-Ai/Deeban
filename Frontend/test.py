import json
import networkx as nx
from pyvis.network import Network

# load JSON
data = json.loads('{"A": "C", "B": "C", "C": "D", "D": "A"}')

G = nx.DiGraph()
for k, v in data.items():
    G.add_edge(k, v)

net = Network(notebook=True)
net.from_nx(G)
net.show("graph.html")
