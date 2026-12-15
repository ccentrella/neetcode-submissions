class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # Perform DFS on each cell
        for row in range(len(board)):
            for column in range(len(board[0])):
                if self.dfs(row, column, board, word, 0, set()):
                    return True

        # If we reach here, no path was found
        return False
    
    def dfs(self, row, column, board, word, index, visited):
        # Base case: Found path
        if index == len(word):
            return True

        # Base case: Out of bounds
        if (row < 0 or row >= len(board)) or (column < 0 or column >= len(board[0])):
            return False

        # Base case: Prune once path is invalid
        if (row, column) in visited or board[row][column] != word[index]:
            return False

        # Keep searching and backtrack once item is not in path
        visited.add((row, column))
        found = (
            self.dfs(row + 1, column, board, word, index + 1, visited) or 
            self.dfs(row, column + 1, board, word, index + 1, visited) or 
            self.dfs(row - 1, column, board, word, index + 1, visited) or
            self.dfs(row, column - 1, board, word, index + 1, visited)
        )
        visited.remove((row, column))

        return found