class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        # First, heapify to get max stones
        # Multiply by -1 to simulate max heap
        stones = [-1 * stone for stone in stones]
        heapq.heapify(stones)

        # Now pop two until there is 0 or 1 left
        while len(stones) > 1:
            heaviest, second_heaviest = -1 * heapq.heappop(stones), -1 * heapq.heappop(stones)
            
            # Readd stone if they are not both equal
            # Flip numbers so it is negative
            if heaviest > second_heaviest:
                heapq.heappush(stones, second_heaviest - heaviest)

        return -1 * stones[0] if stones else 0