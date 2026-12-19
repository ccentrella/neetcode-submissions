class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # Level BFS starting at each rotten fruit
        # Multi-source

        length_rows, length_columns = len(grid), len(grid[0])
        fresh_fruit_count = 0
        num_minutes = 0
        
        visited = set()
        queue = deque()
        for row in range(length_rows):
            for column in range(length_columns):
                if grid[row][column] == 1:
                    fresh_fruit_count += 1
                elif grid[row][column] == 2:
                    queue.append((row, column))

        while queue:
            fruit_changed = False
            for _ in range(len(queue)):
                row, column = queue.popleft()

                # Out of bounds
                if (row < 0 or row >= length_rows) or (column < 0 or column >= length_columns):
                    continue

                # Skip if empty or already visited
                if grid[row][column] == 0 or (row, column) in visited:
                    continue

                # Add neighbors
                queue.append((row + 1, column))
                queue.append((row, column + 1))
                queue.append((row - 1, column))
                queue.append((row, column - 1))

                # Process node
                # Ignore first iteration
                visited.add((row, column))
                if grid[row][column] == 1:
                    fruit_changed = True
                    grid[row][column] = 2
                    fresh_fruit_count -= 1

            if fruit_changed:
                num_minutes += 1

        return num_minutes if not fresh_fruit_count else -1