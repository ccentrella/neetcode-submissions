class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:

        return self.dfs(0, nums, [], [])
    
    def dfs(self, i, nums, current_subset, output):
        if i >= len(nums):
            output.append(current_subset.copy())
            return

        current_subset.append(nums[i])
        self.dfs(i + 1, nums, current_subset, output)
        current_subset.pop()

        self.dfs(i + 1, nums, current_subset, output)

        return output