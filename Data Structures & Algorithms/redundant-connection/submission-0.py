class Solution:

    def __init__(self):
        self.root = []
        self.height = []

    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        # Initialize union find root and height
        # We have same number of nodes as edges
        self.root = [node for node in range(len(edges) + 1)]
        self.height = [0] * (len(edges) + 1)

        # Always update with the latest redundant edge
        redundant_edge = None
        for edge in edges:
            if self.union(edge[0], edge[1]) is False:
                redundant_edge = edge

        return redundant_edge
        
    def find(self, node):
        current = self.root[node]
        while current != self.root[current]:
            self.root[current] = self.root[self.root[current]]
            current = self.root[current]

        return current

    def union(self, node_1, node_2):

        parent_1 = self.find(node_1)
        parent_2 = self.find(node_2)

        # We found the cycle
        if parent_1 == parent_2:
            return False

        if self.height[parent_1] < self.height[parent_2]:
            self.root[parent_1] = parent_2
        elif self.height[parent_2] < self.height[parent_1]:
            self.root[parent_2] = parent_1
        else:
            self.root[parent_1] = parent_2
            self.height[parent_2] += 1