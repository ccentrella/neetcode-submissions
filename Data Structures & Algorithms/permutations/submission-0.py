class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        # For permutations, use choose next decision tree and combine with hashmap
        return self.dfs(nums, set(), [], [])
        
    def dfs(self, nums, used, path, result):

        # Return if path matches size, bc permutation is complete
        if len(path) == len(nums):
            result.append(path[:])
            return

        # We will choose one per slot, make this a for loop
        for i in range(len(nums)):

            num = nums[i]
            if num in used:
                continue

            path.append(num)
            used.add(num)
            self.dfs(nums, used, path, result)
            path.pop()
            used.remove(num)

        return result