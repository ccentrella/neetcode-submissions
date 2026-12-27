class Solution:
    def findCheapestPrice(self, n: int, flights: List[List[int]], src: int, dst: int, k: int) -> int:
        # Get minimum price after k stops
        # k equates to n + 1 levels
        # Use dijkstra's to calculate minimum cost

        adjacency_list = [[] for airport in range(n)]
        for source, destination, cost in flights:
            adjacency_list[source].append((cost, destination))
        
        # Start at -1 to account for both src and dest nodes
        heap = [(0, -1, src)]
        visited = set()
        while heap:
            cost, depth, destination = heapq.heappop(heap)

            # Base case: If visited, skip
            if (cost, destination) in visited:
                continue

            # Base case: Found destination path
            if destination == dst and depth <= k:
                return cost

            # Base case: If depth is already max, skip
            if depth >= k:
                continue

            visited.add((cost, destination))
            for neighbor_cost, neighbor_destination in adjacency_list[destination]:
                heapq.heappush(heap, (cost + neighbor_cost, depth + 1, neighbor_destination))

        # If we reach here, no more levels are possible
        return -1