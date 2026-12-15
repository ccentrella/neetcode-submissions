class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        # Perform DFS on each cell
        for row in range(len(board)):
            for column in range(len(board[0])):
                if self.dfs(row, column, board, word, [], set()):
                    return True

        # If we reach here, no path was found
        return False
    
    def dfs(self, row, column, board, word, path, visited):
        # Base case: Found path
        if "".join(path).upper() == word.upper():
            return True

        # Base case: Already visited
        if (row, column) in visited:
            return False

        # Base case: Prune once path is invalid
        index = len(path) - 1
        if path and path[index].upper() != word[index].upper():
            return False

        # Base case: Out of bounds
        if (row < 0 or row >= len(board)) or (column < 0 or column >= len(board[0])):
            return False

        # Keep searching and backtrack once item is not in path
        path.append(board[row][column])
        visited.add((row, column))
        found = (
            self.dfs(row + 1, column, board, word, path, visited) or 
            self.dfs(row, column + 1, board, word, path, visited) or 
            self.dfs(row - 1, column, board, word, path, visited) or
            self.dfs(row, column - 1, board, word, path, visited)
        )
        path.pop()
        visited.remove((row, column))

        return found