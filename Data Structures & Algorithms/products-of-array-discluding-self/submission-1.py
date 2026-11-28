class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Use two arrays
        # One for products from right side and another from left side

        # Populate left side
        left = [1] + [0] * (len(nums) - 1)
        for index in range(1, len(nums)):
            left[index] = left[index - 1] * nums[index - 1]

        # Populate right side
        right = [0] * (len(nums) - 1) + [1]
        for index in range(len(nums) - 2, -1, -1):
            right[index] = right[index + 1] * nums[index + 1]

        # Now calculate results by multiplying both products
        result = [0] * len(nums)
        for index in range(len(nums)):
            result[index] = left[index] * right[index]

        return result