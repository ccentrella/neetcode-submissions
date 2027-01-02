class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        # Decision Tree:
        # At each level, we can choose one of the items in the dictionary
        # If we ever reach end of string, we have a valid path
        # Otherwise, return false

        self.s = s
        self.wordDict = wordDict
        self.invalid = set()

        return self.dfs(0)

    def dfs(self, start):
        # Base case: If we reach empty string, this is valid
        if not self.s[start:]:
            return True

        # If item is already false, stop recursing
        if start in self.invalid:
            return False
        
        # Now pcheck all words
        for word in self.wordDict:
            if self.s.startswith(word, start) and self.dfs(start + len(word)):
                return True

        # Otherwise, return false
        self.invalid.add(start)

        return False
