class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # Level BFS starting at each rotten fruit
        # Multi-source

        queue = deque()
        length_rows, length_columns = len(grid), len(grid[0])
        for row in range(length_rows):
            for column in range (length_columns):
                if grid[row][column] == 2:
                    queue.append((row, column))

        num_minutes = self.bfs(grid, queue, length_rows, length_columns)

        # Now iterate over grid to make sure all fruit have been rotten
        for row in range(length_rows):
            for column in range(length_columns):
                if grid[row][column] == 1:
                    return -1

        # Otherwise, return the number of minutes
        return num_minutes

    def bfs(self, grid, queue, length_rows, length_columns):

        num_minutes = 0
        visited = set()
        while queue:

            fruit_changed = False
            for _ in range(len(queue)):
                row, column = queue.popleft()

                # Out of bounds
                if (row < 0 or row >= length_rows) or (column < 0 or column >= length_columns):
                    continue

                # Empty cells are a savior
                if grid[row][column] == 0:
                    continue

                # Already visited
                if (row, column) in visited:
                    continue

                # Add neighbors
                queue.append((row + 1, column))
                queue.append((row, column + 1))
                queue.append((row - 1, column))
                queue.append((row, column - 1))

                # Process node
                # Ignore first iteration
                if grid[row][column] == 1:
                    fruit_changed = True
                    grid[row][column] = 2
                visited.add((row, column))

            if fruit_changed:
                num_minutes += 1

        return num_minutes