class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        # Literally same as number of islands, we just have to find largest via max function

        max_island = 0
        visited = set()
        for row in range(len(grid)):
            for column in range(len(grid[0])):
                if grid[row][column] == 0 or (row, column) in visited:
                    continue

                max_island = max(max_island, self.dfs(row, column, grid, visited))

        return max_island

    def dfs(self, row, column, grid, visited):
        # Base case: Out of bounds
        if (row < 0 or row >= len(grid)) or (column < 0 or column >= len(grid[0])):
            return 0

        # Base case: Visited
        if (row, column) in visited:
            return 0

        # Base case: Water, so end traversal
        if grid[row][column] == 0:
            return 0

        visited.add((row, column))
        count = 1

        # Now mark adjacent land as visited
        count += self.dfs(row + 1, column, grid, visited)
        count += self.dfs(row, column + 1, grid, visited)
        count += self.dfs(row - 1, column, grid, visited)
        count += self.dfs(row, column - 1, grid, visited)

        return count