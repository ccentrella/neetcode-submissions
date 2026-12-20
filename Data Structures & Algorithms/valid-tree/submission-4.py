class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        # Definition of tree: Fully connected graph, where E == V - 1
        # Perform DFS and use visited set
        # No items should be visited twice and E should equal V - 1

        # If empty array, it is considered valid
        if len(edges) == 0:
            return True

        # Exit early if count is wrong
        if len(edges) != n - 1:
            return False

        # Generate adjacency list
        adjacency_list = {}
        for source, destination in edges:
            if source not in adjacency_list:
                adjacency_list[source] = []
            if destination not in adjacency_list:
                adjacency_list[destination] = []

            # Undirected, so append both
            adjacency_list[source].append(destination)
            adjacency_list[destination].append(source)

        # Now confirm that all items are visited
        visited = set()
        self.dfs(edges[0][0], adjacency_list, visited)

        return len(visited) == n

    def dfs(self, node, adjacency_list, visited):

        # Required, to avoid infinite loop in case of cycles
        if node in visited:
            return
   
        visited.add(node)
        for edge in adjacency_list[node]:
            self.dfs(edge, adjacency_list, visited)