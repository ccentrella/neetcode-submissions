class Solution:
    def partition(self, s: str) -> List[List[str]]:
        # Check each possible length of string at each iteration

        return self.dfs(0, s, [], [])

    def dfs(self, index, string, path, result):

        if index >= len(string):
            result.append(path[:])
            return

        for j in range(index, len(string)):
            if not self.is_palindrome(string, index, j):
                continue

            path.append(string[index:j+1])
            self.dfs(j + 1, string, path, result)
            path.pop()

        return result

    def is_palindrome(self, string, left, right):
        
        while left < right:
            if string[left] != string[right]:
                return False

            left += 1
            right -= 1

        # If we reach here, string is Palindrome
        return True
