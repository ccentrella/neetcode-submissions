class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        # Create window of size s1
        # As we iterate by 1, check if it a permutation
        # If so, return true
        # Create hashmap
        # Then create hashmap of window and compare

        # Initialize s1 map
        s1_map = {}
        for char in s1:
            s1_map[char] = s1_map.get(char, 0) + 1

        # Now compare this to window
        left = 0
        window_map = {}
        for right in range(len(s2)):
            # Add right item
            window_map[s2[right]] = window_map.get(s2[right], 0) + 1

            # If window is full, slide left
            if (right - left + 1 > len(s1)):
                window_map[s2[left]] -= 1
                if window_map[s2[left]] == 0:
                    del window_map[s2[left]]
                left += 1 

            # Check if window is permutation
            print(s1_map, window_map)
            if s1_map == window_map:
                return True

        # If we reach here, there are no permutations of s1
        return False
            

            