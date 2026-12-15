class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        # Despite the name, this is a subset problem, not a combination problem
        # We need to find the subsets that total a specific combination, rather than size k

        # Use take/skip decision tree, with variant for duplicates
        return self.dfs(0, nums, target, [], 0, [])

    def dfs(self, i, nums, target, path, path_sum, result):

        # Base case: Result equals sum
        if path_sum == target:
            result.append(path[:])
            return

        # Base case: Result is too large
        if i >= len(nums) or path_sum > target:
            return

        # Don't automatically increment by 1 to find all matches
        path.append(nums[i])
        self.dfs(i, nums, target, path, path_sum + nums[i], result)
        path.pop()

        # Now, increment by 1 before traversal
        self.dfs(i + 1, nums, target, path, path_sum, result)

        return result