class Solution:
    def findMin(self, nums: List[int]) -> int:
        # Brute force: Just iterate over array once and find minimum
        minimum = float("inf")
        for num in nums:
            minimum = min(minimum, num)

        return minimum