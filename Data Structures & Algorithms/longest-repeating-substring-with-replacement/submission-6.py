class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        # Keep character count for each letter in window
        # Keep moving until we run out of replacements

        max_length = 0
        count = {}

        left = 0
        for right in range(len(s)):
            # Update count for current character
            count[s[right]] = count.get(s[right], 0) + 1

            # If invalid, shrink window until valid
            while right - left + 1 > k + max(count.values()):
                count[s[left]] -= 1
                left += 1

            # Now update our max
            max_length = max(max_length, right - left + 1)

        return max_length

