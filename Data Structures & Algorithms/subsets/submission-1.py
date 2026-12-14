class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        # For every digit, we either take or skip that digit
        return self.dfs(0, nums, [], [])

    def dfs(self, i, nums, path, result):
        if i >= len(nums):
            result.append(path[:])
            return

        # Include the current digit by appending to path
        path.append(nums[i])
        self.dfs(i + 1, nums, path, result)
        path.pop()

        # Exclude digit
        self.dfs(i + 1, nums, path, result)

        return result