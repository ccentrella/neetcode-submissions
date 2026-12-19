class Solution:

    def __init__(self):
        self.len_rows = 0
        self.len_columns = 0
        self.board = [[]]
        self.invalid = set()

    def solve(self, board: List[List[str]]) -> None:
        # Start at edges of board, and mark are 0s connected to it
        # Then iterate over every row and column and replace with X as long as it is not in that set

        # Mark all invalid items
        self.len_rows, self.len_columns = len(board), len(board[0])
        self.board = board
        for row in range(self.len_rows):
            self.dfs(row, 0)
            self.dfs(row, self.len_columns - 1)
        for column in range(self.len_columns):
            self.dfs(0, column)
            self.dfs(self.len_rows - 1, column)

        # Existing 0s should become X
        for row in range(self.len_rows):
            for column in range(self.len_columns):
                if (row, column) not in self.invalid:
                    board[row][column] = "X"

    def dfs(self, row, column):
        # Out of bounds
        if (row < 0 or row >= self.len_rows) or (column < 0 or column >= self.len_columns):
            return

        # Return if not O or already invalid
        if self.board[row][column] != "O" or (row, column) in self.invalid:
            return

        # Process node
        self.invalid.add((row, column))
        self.dfs(row + 1, column)
        self.dfs(row, column + 1)
        self.dfs(row - 1, column)
        self.dfs(row, column - 1)