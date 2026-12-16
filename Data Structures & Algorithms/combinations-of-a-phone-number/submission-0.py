class Solution:
    def letterCombinations(self, digits: str) -> List[str]:
        # Create choose next tree
        # Choose each next element

        # For empty array, a string of 0 is invalid
        if not digits:
            return []

        return self.dfs(digits, 0, [], [])

    def dfs(self, digits, i, path, result):

        letters = {
            "2": ["a", "b", "c"],
            "3": ["d", "e", "f"],
            "4": ["g", "h", "i"],
            "5": ["j", "k", "l"],
            "6": ["m", "n", "o"],
            "7": ["p", "q", "r", "s"],
            "8": ["t", "u", "v"],
            "9": ["w", "x", "y", "z"]
        }

        # Base case: equal to target
        if len(path) == len(digits):
            result.append("".join(path))
            return result

        # 1. We need to always press each digit in order
        # Use for loop for this
        digit = digits[i]
        for letter in letters[digit]:
            path.append(letter)
            self.dfs(digits, i + 1, path, result)
            path.pop()

        return result