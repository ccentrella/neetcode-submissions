class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # First, build array with left product
        result = [1] + [0] * (len(nums) - 1)
        for index in range(1, len(nums)):
            result[index] = result[index-1] * nums[index-1]

        # Now, multiple by value for right side
        postfix = 1
        for index in range(len(nums) - 2, -1, -1):
            postfix *= nums[index+1]
            result[index] *= postfix

        return result