class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        # Decision Tree:
        # Take or skip for each item in array
        # First level is take or skip first item, etc.

        self.cache = {}

        return self.dfs(0, -1, nums)

    def dfs(self, index, previous, nums):
        # Base case: end of array
        if index == len(nums):
            return 0

        # Already in cache
        if (index, previous) in self.cache:
            return self.cache[(index, previous)]

        skip = self.dfs(1 + index, previous, nums)
        take = 0
        if previous == -1 or nums[previous] < nums[index]:
            take = 1 + self.dfs(1 + index, index, nums)

        self.cache[(index, previous)] = max(skip, take)

        return self.cache[(index, previous)]