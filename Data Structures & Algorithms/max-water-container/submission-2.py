class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # Max water is distance between two points x the lowest of the heights
        # Start by comparing widest containers
        # Calculate the volume and compare to max
     
        # Brute Force: O(n^2), compare every height a to every height b
        # Two Pointers: Continually advance shortest path by 1
        # It doesn't matter if moving right side doubles height, if left side is less, it won't make any difference
        # So we are guaranteed to move in the right direction by updating the shorter height
        left, right = 0, len(heights) - 1
        max_volume = 0
        while left < right:
            volume = min(heights[left], heights[right]) * (right - left)
            max_volume = max(max_volume, volume)

            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1

        return max_volume