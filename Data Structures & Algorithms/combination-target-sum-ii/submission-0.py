class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        # Classic subset with duplicates
        # First, sort
        candidates.sort()
        return self.dfs(0, candidates, target, [], 0, [])

    def dfs(self, i, candidates, target, path, current_sum, result):
        # if sum is target, add and return
        if current_sum == target:
            result.append(path[:])
            return

        # if i exceeds bounds or sum is too large, return
        if current_sum > target or i >= len(candidates):
            return

        # Check by including item
        path.append(candidates[i])
        self.dfs(i + 1, candidates, target, path, current_sum + candidates[i], result)
        path.pop()

        # Check without including item
        while i + 1 < len(candidates) and candidates[i] == candidates[i + 1]:
            i += 1
        self.dfs(i + 1, candidates, target, path, current_sum, result)

        return result