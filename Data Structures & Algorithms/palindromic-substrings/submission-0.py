class Solution:
    def countSubstrings(self, s: str) -> int:
        # Brute force: Count all substrings and return ones that are palindromes
        # Alternatively, we can expand outward
        count = 0

        # Odd palindromes and single characters
        for index in range(len(s)):
            left, right = index, index
            while left >= 0 and right < len(s) and s[left] == s[right]:
                count += 1

                left -= 1
                right += 1

        # Even palindromes
        for index in range(1, len(s)):
            left, right = index - 1, index
            while left >= 0 and right < len(s) and s[left] == s[right]:
                count += 1

                left -= 1
                right += 1

        return count
