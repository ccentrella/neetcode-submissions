class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # Need to determine when we see land if it is part of an existing island

        # Have hashset to determine what land has been visited
        # Perform DFS starting on each island

        # Iterate over each row, column
        # If it is land and also unvisited, then perform dfs on it and increment islands by 1
        # If it is visited land, everything it touches will already be visited

        visited = set()
        island_count = 0
        for row in range(len(grid)):
            for column in range(len(grid[0])):
                if grid[row][column] == "0" or (row, column) in visited:
                    continue

                # Otherwise, we found a new island
                island_count += 1
                self.dfs(row, column, grid, visited)

        return island_count

    def dfs(self, row, column, grid, visited):
        # Handle out of bounds
        if (row < 0 or row >= len(grid)) or (column < 0 or column >= len(grid[0])):
            return

        # If already visited, exit
        if (row, column) in visited:
            return

        # If water, exit
        if grid[row][column] == "0":
            return

        # Mark this node as visited
        visited.add((row, column))

        # Now add all related nodes
        self.dfs(row + 1, column, grid, visited)
        self.dfs(row, column + 1, grid, visited)
        self.dfs(row - 1, column, grid, visited)
        self.dfs(row, column - 1, grid, visited)

                