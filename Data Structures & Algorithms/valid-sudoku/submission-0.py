class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        # Brute force: Iterate over each row for each row, etc
        # Hashing: Create a hashmap for each row, for each column, and for each group

        # Confirm no rows contain duplicates
        for row_index in range(9):
            visited = set()
            for column_index in range(9):
                value = board[row_index][column_index]
                if value in visited and value != ".":
                    return False
                visited.add(value)

        # Confirm no columns contain duplicates
        for column_index in range(9):
            visited = set()
            for row_index in range(9):
                value = board[row_index][column_index]
                if value in visited and value != ".":
                    return False
                visited.add(value)

        # Confirm no groups contain duplicates
        ranges = [
            # First upper third
            (0, 2, 0, 2),
            (0, 2, 3, 5),
            (0, 2, 6, 8),
            # Second upper third
            (3, 5, 0, 2),
            (3, 5, 3, 5),
            (3, 5, 6, 8),
            # Last upper third
            (6, 8, 0, 2),
            (6, 8, 3, 5),
            (6, 8, 6, 8)
        ]
        for row_start, row_end, column_start, column_end in ranges:
            visited = set()
            for row_index in range(row_start, row_end + 1):
                for column_index in range(column_start, column_end + 1):
                    value = board[row_index][column_index]
                    if value in visited and value != ".":
                        return False
                    visited.add(value)

        # If we reach here, the board is not invalid
        return True
     
     # O(M x N) Time, Space
     # However, because this is 9 x 9, technically that is constant Time, but I think O(M x N) makes more sense