class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        # Dijkstra's

        # Make adjacency list
        adjacency_list = {key:[] for key in range(1, n + 1)}
        for source, target, time in times:
            adjacency_list[source].append((time, target))

        # Add first node
        heap = [(0, k)]
        visited = set()
        minimum_time = 0
        while heap:
            time, node = heapq.heappop(heap)

            # Check for visited
            if node in visited:
                continue

            # Process
            visited.add(node)
            minimum_time = max(minimum_time, time)
            for neighbor_time, neighbor in adjacency_list[node]:
                heapq.heappush(heap, (time + neighbor_time, neighbor))

        # Confirm that all items have been visited, else invalid
        return minimum_time if len(visited) == n else -1
