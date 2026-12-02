class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # Since it is only uppercase and lowercase, first though is that some sort of hash table in involved
        # Similar to last problem, but here we have a variable sliding window to determine minimum

        # create alias variables for easier readability
        string, pattern = s, t

        # Create hashmap to store the frequency of each character in pattern
        pattern_map = {}
        for char in pattern:
            pattern_map[char] = pattern_map.get(char, 0) + 1

        # Create sliding window and compare window to pattern_map
        window_map = {}
        minimum_string = ""
        left = 0
        matched_count = 0
        for right in range(len(string)):
            window_map[string[right]] = window_map.get(string[right], 0) + 1
            if window_map[string[right]] == pattern_map.get(string[right], 0):
                matched_count += 1

            # Shrink the window if it is valid
            # Compare to pattern map here instead of pattern for duplicates edge case
            while matched_count == len(pattern_map) and left <= right:
                window_string = string[left:right+1]
                if minimum_string == "" or len(window_string) < len(minimum_string):
                    minimum_string = window_string

                window_map[string[left]] -= 1
                if window_map[string[left]] == pattern_map.get(string[left], 0) - 1:
                    matched_count -= 1

                left += 1

        return minimum_string