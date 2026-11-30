class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # If strings are not same length, definitely not anagram
        if len(s) != len(t):
            return False

        # Build hashmap and simultaneously subtract
        chars = {}
        for index in range(len(s)):
            s_char, t_char = s[index], t[index]
            chars[s_char] = chars.get(s_char, 0) + 1
            chars[t_char] = chars.get(t_char, 0) - 1

        # Validate there are no characters
        for frequency in chars.values():
            if frequency != 0:
                return False

        # Otherwise, we have an anagram
        return True