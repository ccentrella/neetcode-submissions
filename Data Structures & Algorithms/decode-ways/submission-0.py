class Solution:
    def __init__(self):
        self.cache = {}

    def numDecodings(self, s: str) -> int:
        # Decision Tree:
        # Choose next element, where we record each option for the next digit
        # Once we are at end, add this to count
        # Base case is when we have reached end of string

        return self.dfs(s, 0)

    def dfs(self, s, index):

        # Base case: If string is now empty, we found new path
        if s[index:] == "":
            return 1

        # Base case: If string begins with 0, it is invalid
        if s[index] == "0":
            return 0

        # Value is already stored in cache
        if index in self.cache:
            return self.cache[index]

        one_digit = self.dfs(s, index + 1)

        # If applicable, check path with two digits
        two_digits = 0
        if index + 1 < len(s):
            first_second = int(s[index:index+2])
            if 10 <= first_second <= 26:
                two_digits = self.dfs(s, index + 2)

        self.cache[index] = one_digit + two_digits

        return self.cache[index]


