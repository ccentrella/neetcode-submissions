class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        max_return = 0
        left = 0
        for right in range(len(prices)):
            while left < right and prices[left] >= prices[right]:
                left += 1
            max_return = max(max_return, prices[right] - prices[left])

        return max_return