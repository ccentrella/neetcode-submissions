class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        # For each minute, water level for entire grid is t
        # Can swim horizontally and vertically at that water level, if elevation is equal to or greater than original elevation
        # Start at 0,0

        # Brute force: Perform dfs for each minute, this may probably cause TLE
        # Cannot use level order traversal here, because each minute affects entire water level, not just reaching the next node
        
        self.length_rows = len(grid)
        self.length_columns = len(grid[0])

        # Preinitialize count to water level at root node, so we check source
        count = grid[0][0]

        # Increment minute every time DFS cannot reach node successfully
        while not self.dfs(0, 0, grid, set(), count):
            count += 1

        return count

    def dfs(self, row, column, grid, visited, t):
        # Base case: Out of bounds
        if (row < 0 or row >= self.length_rows) or (column < 0 or column >= self.length_columns):
            return False

        # Base case: invalid
        # We already check source when pushing, so only check destination
        if grid[row][column] > t:
            return False

        # Base case: Reaches destination
        if (row, column) == (self.length_rows - 1, self.length_columns - 1):
            return True

        # Base case: visited (new set for each minute)
        if (row, column) in visited:
            return False

        # Process
        visited.add((row, column))
        
        is_valid = any([
            self.dfs(row + 1, column, grid, visited, t),
            self.dfs(row, column + 1, grid, visited, t),
            self.dfs(row - 1, column, grid, visited, t),
            self.dfs(row, column - 1, grid, visited, t)
        ])

        return is_valid
