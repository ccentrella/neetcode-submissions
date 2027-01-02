class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        # Use Kadane's algorithm
        # We need minimum and maximum
        largest_max = float("-inf")
        current_max, current_min = 1, 1
        for num in nums:
            temp = current_max * num
            current_max = max(current_max * num, current_min * num, num)
            current_min = min(temp, current_min * num, num)

            largest_max = max(current_max, largest_max)

        return largest_max
