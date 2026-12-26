class Solution:
    def findItinerary(self, tickets: List[List[str]]) -> List[str]:
        # Hierholzer's algorithm
        # Build adjacency list
        adjacency_list = {}
        for source, destination in tickets:
            if source not in adjacency_list:
                adjacency_list[source] = []
            if destination not in adjacency_list:
                adjacency_list[destination] = []
            heapq.heappush(adjacency_list[source], destination)

        result = []
        self.dfs("JFK", adjacency_list, result)

        # Now return in reverse order
        return result[::-1]


    def dfs(self, node, adjacency_list, result):
        while adjacency_list[node]:
            self.dfs(heapq.heappop(adjacency_list[node]), adjacency_list, result)
        
        # Now append to route
        result.append(node)