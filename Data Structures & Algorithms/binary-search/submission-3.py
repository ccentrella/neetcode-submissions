class Solution:
    def search(self, nums: List[int], target: int) -> int:
        left, right = 0, len(nums) - 1
        while left <= right:
            midpoint = left + (right - left) // 2

            if nums[midpoint] == target:
                return midpoint
            elif nums[midpoint] > target:
                right = midpoint - 1
            else:
                left = midpoint + 1

        # If we reach here, there is no solution
        return -1