class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # Brute force: Compare every character with every other character

        # Optimized version: Use sliding window
        # On each iteration, keep removing from left side until item is not in set

        seen = set()
        left = 0
        maximum_length = 0
        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1

            seen.add(s[right])
            maximum_length = max(maximum_length, right - left + 1)

        return maximum_length