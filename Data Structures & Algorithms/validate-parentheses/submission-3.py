class Solution:
    def isValid(self, s: str) -> bool:
        map = {
            "]": "[",
            ")": "(",
            "}": "{"
        }

        stack = []
        for char in s:
            if char in ["(", "[", "{"]:
                stack.append(char)
            elif len(stack) > 0 and stack[-1] == map[char]:
                stack.pop()
            else:
                return False

        return len(stack) == 0