# Choose next, each level represents column of queen

class Solution:
    def __init__(self):
        self.length = 0
        self.columns = set()
        self.positive_diagonal = set()
        self.negative_diagonal = set()

        self.path = []
        self.result = []

    def solveNQueens(self, n: int) -> List[List[str]]:
        
        self.length = n
        self.path = [[0] * n for _ in range(n)]

        self.backtrack(0)

        # Now convert it to correct format
        # Outer and middle array is fine, but innermost array for row should be a string instead
        parsed_result = [
            ["".join(["." if not column else "Q" for column in row]) for row in answer]
            for answer in self.result
        ]

        return parsed_result

    def backtrack(self, row):
        # Once we reach end of board, return valid result
        if row >= self.length:
            self.result.append([row[:] for row in self.path])

        # Check each column, starting at level 0
        for column in range(self.length):

            is_invalid = (
                column in self.columns or 
                row + column in self.positive_diagonal or 
                row - column in self.negative_diagonal
            )
            if is_invalid:
                continue

            # Add item
            self.path[row][column] = 1
            self.columns.add(column)
            self.positive_diagonal.add(row + column)
            self.negative_diagonal.add(row - column)

            # Traverse
            self.backtrack(row + 1)

            # Backtrack
            self.path[row][column] = 0
            self.columns.remove(column)
            self.positive_diagonal.remove(row + column)
            self.negative_diagonal.remove(row - column)