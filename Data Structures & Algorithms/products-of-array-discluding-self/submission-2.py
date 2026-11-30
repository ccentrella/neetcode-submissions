class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # Solution 1: Brute force (O(n^2))
        # Solution 2: Division
        # Solution 3: Addition (shown here)

        # First: create two subarrays to represent the left and right products
        # Start at the second and second last elements, respectively
        left_product = [1] + [0] * (len(nums) - 1)
        for index in range(1, len(nums)):
            left_product[index] = left_product[index-1] * nums[index-1]

        right_product = [0] * (len(nums) - 1) + [1]
        for index in range(len(nums) - 2, -1, -1):
            right_product[index] = right_product[index+1] * nums[index+1]

        # Now combine these together
        result = [0] * len(nums)
        for index in range(len(nums)):
            result[index] = left_product[index] * right_product[index]

        return result