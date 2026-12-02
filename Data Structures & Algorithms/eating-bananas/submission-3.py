class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        # Problem: Each hour, Koko can eat up to x number of bananas, but only from a single pile.
        # We only give Koko some amount of hours to eat all of the bananas

        # Take number of hours and subtract from length of pile
        # If we get 0, then we need the maximum
      
        # Otherwise, we have h - len(piles) spare hours
        # This means at most h - len(piles) piles can have h or less bananas remaining, or a pile can have multiples of this amount but others are full
        # For each rate, we need to calculate the number of replacements
        # Use binary search to try different rates

        # If we have no additional hours, we have to finish each pile in one hour
        max_pile = max(piles)
        if h == len(piles):
            return max_pile

        # In the worst case, our rate must be as high as the largest pile
        minimum_rate = max_pile
        left = 1 # Min rate is 1, not 0
        right = max_pile - 1
        while left <= right:
            rate = left + (right - left) // 2
            replacements_needed = 0
            for pile in piles:
                # We use double negation here for upper bound integer division
                replacements_needed += -(-pile // rate) - 1

            # Even if there are no extras, there may be a better solution
            # which avoids wasting parts of some of the hours
            if h - len(piles) >= replacements_needed:
                minimum_rate = min(minimum_rate, rate)
                right = rate - 1
            else:
                left = rate + 1

        return minimum_rate
            
