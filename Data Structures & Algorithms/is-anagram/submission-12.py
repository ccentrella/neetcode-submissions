class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # If strings are not same length, definitely not anagram
        if len(s) != len(t):
            return False

        # Step 1: Build hashmap for s
        chars = {}
        for char in s:
            chars[char] = chars.get(char, 0) + 1

        # Step 2: Subtract for each item in t
        for char in t:
            chars[char] = chars.get(char, 0) - 1

        # Step 3: Validate there are no characters
        for frequency in chars.values():
            if frequency != 0:
                return False

        # Otherwise, we have an anagram
        return True