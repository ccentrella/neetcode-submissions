class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Brute Force
        # For every start value, check every end value

        # Sliding window
        # Start at 0, 1
        # At least iteration, if distance is positive, update max
        # If left pointer is greater than right, update left
        # Else, update right

        # Stocks can only be bought and sold if there are at least two days
        if (len(prices) == 1):
            return 0

        max_return = 0
        left, right = 0, 1
        while left < len(prices) - 1 and right < len(prices):
            # This condition must be before the next elif
            if right <= left:
                right += 1
            elif prices[left] >= prices[right]:
                left += 1
            else:
                max_return = max(prices[right] - prices[left], max_return)
                right += 1

        return max_return