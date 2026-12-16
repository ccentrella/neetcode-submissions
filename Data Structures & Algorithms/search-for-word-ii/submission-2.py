class PrefixTreeNode:
    def __init__(self):
        self.children = {}
        self.is_word = False
        self.ref_count = 0

class PrefixTree:
    def __init__(self):
        self.root = PrefixTreeNode()

    def add(self, path):
        current = self.root
        for char in path:
            if char not in current.children:
                current.children[char] = PrefixTreeNode()
            current = current.children[char]
            current.ref_count += 1

        # Now set last character to true to represent word
        current.is_word = True
            
    def prefix_matches(self, path, is_word=False):
        current = self.root
        for char in path:
            if char not in current.children:
                return False
            current = current.children[char]

        # This path is valid so far for at least one word
        # Alternatively, we can check if path itself is a word
        return current.is_word if is_word else True

    def prune(self, path):
        parent = None
        current = self.root
        for char in path:
            parent = current
            current = current.children[char]
            current.ref_count -= 1

            # Once the path is 0, delete this node and all downstream nodes
            if current.ref_count == 0:
                del parent.children[char]
                break

        # This is no longer a word, required to avoid duplicates
        current.is_word = False

class Solution:
    def __init__(self):
        self.result = []
        self.trie = PrefixTree()

    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        # Word Search II is very similar to Word Search I. We just need to add a prefix tree that we preload for all words, then check for prefix on each step.

        # Load trie
        for word in words:
            self.trie.add(word)

        # Call DFS starting on each node
        for row in range(len(board)):
            for column in range(len(board[0])):
                self.dfs(board, row, column, set(), [])

        return self.result

    def dfs(self, board, row, column, visited, path):
        # Base case: word found
        # Do not return because we could have additional words with same prefix
        if self.trie.prefix_matches(path, is_word=True):
            self.result.append("".join(path))
            self.trie.prune(path)

        # Base case: prune
        if (row, column) in visited or not self.trie.prefix_matches(path):
            return

        # Base out of bounds
        if (row < 0 or row >= len(board)) or (column < 0 or column >= len(board[0])):
            return

        # Now run recursively
        path.append(board[row][column])
        visited.add((row, column))

        self.dfs(board, row + 1, column, visited, path)
        self.dfs(board, row, column + 1, visited, path)
        self.dfs(board, row, column - 1, visited, path)
        self.dfs(board, row - 1, column, visited, path)

        visited.remove((row, column))
        path.pop()