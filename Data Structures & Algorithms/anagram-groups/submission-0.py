class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # Create tuple for each item and store in hashmap
        map = {}
        for str in strs:
            count = [0] * 26
            for char in str:
                count[ord(char) - ord("a")] += 1
            
            chars = tuple(count)
            map.setdefault(chars, []).append(str)

        # Now we need to group everything that is in map
        return list(map.values())