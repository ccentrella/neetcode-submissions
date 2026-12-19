class Solution:

    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # Use BFS since this is a shortest path problem

        # Optimization: Only need to perform BFS on our treasure chests, not every cell
        queue = deque()
        for row in range(len(grid)):
            for column in range(len(grid[0])):
                if grid[row][column] == 0:
                    queue.append((row, column))

        self.bfs(grid, queue)

    def bfs(self, grid, queue):
        visited = set()
        count = 0
        while queue:
            for _ in range(len(queue)):
                row, column = queue.popleft()

                # Out of bounds
                if (row < 0 or row >= len(grid)) or (column < 0 or column >= len(grid[0])):
                    continue

                # Ignore if already visited
                if (row, column) in visited:
                    continue

                # Ignore if water
                if grid[row][column] == -1:
                    continue

                # Add neighbors to queue
                queue.append((row + 1, column))
                queue.append((row, column + 1))
                queue.append((row - 1, column))
                queue.append((row, column - 1))

                # Process item
                grid[row][column] = min(grid[row][column], count)
                visited.add((row, column))

            count += 1

