class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        # Return all possible permutations, combined with syntax check
        return self.dfs(n, [], [])

    def dfs(self, n, path, result):
        # Base case: Confirm that parenthesis are valid
        if len(path) == 2 * n and self.parentheses_valid(path):
            result.append("".join(path))
            return

        # If not valid, return immediately
        if len(path) == 2 * n:
            return

        # Now generate the parenthesis
        for char in ["(", ")"]:
            path.append(char)
            self.dfs(n, path, result)
            path.pop()

        return result

    def parentheses_valid(self, parentheses):
        stack = []
        for item in parentheses:
            if item == "(":
                stack.append(item)
            else:
                if stack and stack[-1] == "(":
                    stack.pop()
                else:
                    return False

        # If we reach here, it is valid if stack is empty
        return len(stack) == 0