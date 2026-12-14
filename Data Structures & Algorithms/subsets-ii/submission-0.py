class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        # Same as subsets 1, except this time duplicates are allowed
        # First, sort the array
        # Then, keep expanding i before proceeding with exclude path

        nums.sort()
        return self.dfs(0, nums, [], [])

    def dfs(self, i, nums, path, result):
        # Base case: Stop once i has reached length of array
        if i >= len(nums):
            result.append(path[:])
            return

        # First include the value by adding to path
        path.append(nums[i])
        self.dfs(i + 1, nums, path, result)
        path.pop()

        # Now exclude the value, but first update i
        while i + 1 < len(nums) and nums[i] == nums[i + 1]:
            i += 1
        self.dfs(i + 1, nums, path, result)

        return result

        # Time Complexity: O(2^n), which is not affected by sorting
        # Space Complexity: O(n), one level per each digit 