class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        
        maximum_return = 0
        left, right = 0, 1
        while right < len(prices):
            # If we find a cheaper price, update left
            if prices[right] < prices[left]:
                left = right

            maximum_return = max(maximum_return, prices[right] - prices[left])
            right += 1

        return maximum_return