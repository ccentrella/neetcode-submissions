class Solution:

    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # Use BFS since this is a shortest path problem

        # Optimization: Only need to perform BFS on our treasure chests, not every cell
        queue = deque()
        length_rows = len(grid)
        length_columns = len(grid[0])
        
        for row in range(length_rows):
            for column in range(length_columns):
                if grid[row][column] == 0:
                    queue.append((row, column))

        self.bfs(grid, queue, length_rows, length_columns)

    def bfs(self, grid, queue, length_rows, length_columns):
        visited = set()
        count = 0
        while queue:
            for _ in range(len(queue)):
                row, column = queue.popleft()

                # Ignore if already visited
                if (row, column) in visited:
                    continue

                # Out of bounds
                if (row < 0 or row >= length_rows) or (column < 0 or column >= length_columns):
                    continue

                # Ignore unless land; treasures are expected for first iteration
                if (grid[row][column] == -1) or (grid[row][column] == 0 and count > 0):
                    continue

                # Add neighbors to queue
                queue.append((row + 1, column))
                queue.append((row, column + 1))
                queue.append((row - 1, column))
                queue.append((row, column - 1))

                # Process item
                grid[row][column] = count
                visited.add((row, column))

            count += 1

