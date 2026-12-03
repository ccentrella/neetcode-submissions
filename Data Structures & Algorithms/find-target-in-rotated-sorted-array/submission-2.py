class Solution:
    def search(self, nums: List[int], target: int) -> int:
        
        # This is very similar to previous problem
        # All we have to do is first the minimum, then use that to find left, right of the sorted array
        # Run binary search on this a second time and we will find the result

        # First, find the minimum
        left = 0
        right = len(nums) - 1
        while left < right:
            mid = left + (right - left) // 2
            if nums[mid] < nums[right]:
                right = mid
            else:
                left = mid + 1

        # Now, use this to get coordinates, where left is our minimum
        # We will extend the array, then update offset before actual lookup
        rotation_count = left
        right = left + len(nums) - 1
        while left <= right:
            # Must find actual index since array is rotated
            mid = left + (right - left) // 2
            mid_actual = mid % len(nums)

            if nums[mid_actual] == target:
                return mid_actual
            elif nums[mid_actual] > target:
                right = mid - 1
            else:
                left = mid + 1

        # If we reach this point, the target does not exist
        return -1