class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        # Optimization: Only update if our max frequency changes
        # This way, we can get O(n) time instead of O(26) time, which makes a different for small input

        max_length = 0
        count = {}
        max_frequency = 0

        left = 0
        for right in range(len(s)):
            # First, expand the window by 1 and update max frequency
            count[s[right]] = count.get(s[right], 0) + 1
            max_frequency = max(max_frequency, count[s[right]])

            # Now reduce our window until it is valid
            # This may technically skip some but it doesn't matter, because we are finding longest length, not number of possible instances of longest length
            while right - left + 1 > max_frequency + k:
                count[s[left]] -= 1
                left += 1

            # Now update max length
            max_length = max(right - left + 1, max_length)

        return max_length