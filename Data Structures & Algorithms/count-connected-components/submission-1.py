class Solution:
    def __init__(self):
        self.parent = []
        self.rank = []

    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # Start off at n and decrement each time we union
        self.parent = [node for node in range(n)]
        self.rank = [0] * n
        
        connected_component_count = n
        for node_1, node_2 in edges:
            connected_component_count -= self.union(node_1, node_2)
        
        return connected_component_count

    def find(self, node):
        # We will eventually have a loop here, since we initialized 
        # each node's parent to point to itself
        current = self.parent[node]
        while current != self.parent[current]:
            # Set each ancestor's parent to its grandparent
            self.parent[current] = self.parent[self.parent[current]]
            current = self.parent[current]
        return current

    def union(self, node_1, node_2):
        node_1_parent = self.find(node_1)
        node_2_parent = self.find(node_2)

        # If we aren't performing union operation, don't update count
        if node_1_parent == node_2_parent:
            return 0

        if self.rank[node_1_parent] < self.rank[node_2_parent]:
            self.parent[node_1_parent] = node_2_parent
        elif self.rank[node_1_parent] > self.rank[node_2_parent]:
            self.parent[node_2_parent] = node_1_parent
        else:
            self.parent[node_1_parent] = node_2_parent
            self.rank[node_2_parent] += 1

        return 1