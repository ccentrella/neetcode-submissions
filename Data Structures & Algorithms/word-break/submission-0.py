class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # Decision Tree:
        # At each level, we can choose one of the items in the dictionary
        # If we ever reach end of string, we have a valid path
        # Otherwise, return false

        self.s = s
        self.wordDict = wordDict
        self.invalid = set()

        # Start DFS on each possible word (0th level)
        return any(self.dfs(0, word) for word in wordDict) 

    def dfs(self, start, word):
        # Base case: If we reach empty string, this is valid
        if not self.s[start:]:
            return True

        # If item is already false, stop recursing
        if (start, word) in self.invalid:
            return False

        # Base case: If string does not start with word, path is invalid
        len_word = len(word)
        if len(self.s[start:]) < len_word or self.s[start:start + len_word] != word:
            return False

        # Otherwise check all words and return True if any paths are valid
        result = any(self.dfs(start + len_word, word) for word in self.wordDict)
        if not result:
            self.invalid.add((start, word))

        return result