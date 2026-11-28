class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        map = {char: 0 for char in s + t}
        for char in s:
            map[char] += 1

        for char in t:
            map[char] -= 1

        for value in map.values():
            if value != 0:
                return False

        # Otherwise, we have an anagram
        return True