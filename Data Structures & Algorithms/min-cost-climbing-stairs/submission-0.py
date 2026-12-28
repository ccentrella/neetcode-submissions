class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        # Climbing either one or two stairs counts as cost
        # Problem is that each height has different cost
        # We can start at either the 0th index or 1th index, so run twice and take best cost of both of them. Alternatively, we could store additional running variables.
        # Top of the stairs is just past the left index

        # At each step evaluate cost of taking each floor
        # Then save total cost starting at each position

        # Prepopulate base cases
        # We can start at 0 or 1
        total_cost = { 0: 0, 1: 0 }
        return self.memoization(len(cost), cost, total_cost)
    
    def memoization(self, i, cost, total_cost):
        # If cached, return cached value
        # Early base cases are handled by total_cost
        if i in total_cost:
            return total_cost[i]

        # Total cost is minimum of one step and two steps
        total_cost[i] = min(
            cost[i-1] + self.memoization(i-1, cost, total_cost),
            cost[i-2] + self.memoization(i-2, cost, total_cost)
        )

        return total_cost[i]

            
