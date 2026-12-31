class Solution:
    def longestPalindrome(self, s: str) -> str:
        # Instead of shrinking, expand outwards if valid
        # We start at each possible index
        max_string = s[0]
        # Avoid last indexes, since we need to check before/after
        # Must do odd and even
        # Odd
        for index in range(len(s)):
            left, right = index, index
            while left >= 0 and right < len(s) and s[left] == s[right]:
                if right - left >= len(max_string):
                    max_string = s[left:right+1]

                left -= 1
                right += 1
        # Even
        for index in range(1, len(s)):
            left, right = index - 1, index
            if s[left] != s[right]:
                continue

            while left >= 0 and right < len(s) and s[left] == s[right]:
                if right - left >= len(max_string):
                    max_string = s[left:right+1]

                left -= 1
                right += 1

        return max_string