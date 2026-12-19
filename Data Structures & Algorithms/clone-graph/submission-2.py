"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        # Graph is connected, so we need to perform dfs once for entire graph
        # Must keep track of nodes in hashmap, so we can update children for undirected graph

        return self.dfs(node, {})

    def dfs(self, node, graph):

        if node is None:
            return

        # Base case: Node already created, so return existing reference
        if node in graph:
            return graph[node]

        # Create node
        new_node = Node(node.val)
        graph[node] = new_node

        # Add its children
        for neighbor in node.neighbors:
            new_node.neighbors.append(self.dfs(neighbor, graph))

        return new_node