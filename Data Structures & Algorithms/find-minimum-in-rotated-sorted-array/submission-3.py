class Solution:
    def findMin(self, nums: List[int]) -> int:
        # Solution 2: Use binary search

        # We need to perform binary search to find the pivot element

        minimum = nums[0]

        left = 0
        right = len(nums) - 1
        while left <= right:
            mid = left + (right - left) // 2

            # 1. Smaller than right: Move right pointer
            # 2. Smaller than left: Move left pointer

            if nums[mid] < nums[right]:
                right = mid - 1
            else:
                left = mid + 1

            minimum = min(minimum, nums[mid])
            
        return minimum
