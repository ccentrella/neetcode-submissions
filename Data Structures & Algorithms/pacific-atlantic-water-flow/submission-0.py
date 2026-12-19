class Solution:
    def __init__(self):
        self.grid = [[]]
        self.len_rows = 0
        self.len_columns = 0

    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        # Cells that border both oceans automatically are valid
        # This is Bottom Left and Top Right cells
        # Otherwise the cell needs to be able to travel into both oceans

        # Start on border, and perform DFS on each of these nodes
        # Will record nodes that can reach Pacific
        # Repeat for Atlantic
        # Then combine these results

        self.len_rows, self.len_columns = len(heights), len(heights[0])
        self.grid = heights

        # Check for nodes that reach Atlantic Ocean and Pacific Ocean separately
        atlantic = set()
        pacific = set()
        for row in range(self.len_rows):
            self.dfs(row, 0, [], pacific)
            self.dfs(row, self.len_columns - 1, [], atlantic)
        for column in range(self.len_columns):
            self.dfs(0, column, [], pacific)
            self.dfs(self.len_rows - 1, column, [], atlantic)

        # Now combine these two
        return list(atlantic & pacific)

    def dfs(self, row, column, path, reachable):
        # Out of bounds
        if (row < 0 or row >= self.len_rows) or (column < 0 or column >= self.len_columns):
            return

        # Return, cell is not high enough
        # Note, we are not adding item to visited here
        if path and self.grid[row][column] < path[-1]:
            return

        # Return, already reachable
        if (row, column) in reachable:
            return

        # Process
        reachable.add((row, column))
        path.append(self.grid[row][column])

        self.dfs(row + 1, column, path, reachable)
        self.dfs(row, column + 1, path, reachable)
        self.dfs(row - 1, column, path, reachable)
        self.dfs(row, column - 1, path, reachable)

        path.pop()
