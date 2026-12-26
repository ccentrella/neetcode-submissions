class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:
        # Need total cost of MST

        visited = set()
        heap = [(0, points[0][0], points[0][1])]
        cost = 0
        while heap:
            distance, x, y = heapq.heappop(heap)

            if (x, y) in visited:
                continue

            # Process node
            visited.add((x, y))
            cost += distance
            for x_j, y_j in points:
                if (x_j, y_j) not in visited:
                    distance = abs(x - x_j) + abs(y - y_j)
                    heapq.heappush(heap, (distance, x_j, y_j))

        # Now return total distance
        return cost