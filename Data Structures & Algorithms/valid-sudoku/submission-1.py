class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # Brute force: Iterate over each row for each row, and repeat for column and group
        # Hashing: Confirm elements have now already been seen

        # Evaluate each of the three independently: row, column, group
        # Rows
        for row in range(len(board)):
            seen = set()
            for column in range(len(board[0])):
                if board[row][column] in seen and board[row][column] != ".":
                    return False
                seen.add(board[row][column])

        # Columns
        for column in range(len(board[0])):
            seen = set()
            for row in range(len(board)):
                if board[row][column] in seen and board[row][column] != ".":
                    return False
                seen.add(board[row][column])

        # Groups
        seen = set()
        for row in range(len(board)):
            for column in range(len(board[0])):
                group = (row // 3) * 3 + column // 3
                if (group, board[row][column]) in seen and board[row][column] != ".":
                    return False
                seen.add((group, board[row][column]))
        
        # If we reach here, the board is valid
        return True