class Solution:
    def __init__(self):

        self.cache = {}

    def coinChange(self, coins: List[int], amount: int) -> int:
        # Decision Tree
        # Which coin do we take next
        # If we ever reach a path that is > than amount, exit immediately
        # Each time we reach path, update minimum
        # Return minimum once we are done

        result = self.dfs(coins, amount)
        
        return result if result != float("inf") else -1

    def dfs(self, coins, remaining):

        # Base case: Exceeded amount
        if remaining < 0:
            return float("inf")

        # Base case: Valid combination
        if not remaining:
            return 0
        
        # Return if already in cache
        if remaining in self.cache:
            return self.cache[remaining]

        # Now evaluate all cases
        fewest = min(1 + self.dfs(coins, remaining - coin) for coin in coins)
        self.cache[remaining] = fewest

        return fewest