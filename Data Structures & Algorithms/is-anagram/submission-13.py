class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # If characters do not match, it is not an anagram
        if len(s) != len(t):
            return False

        # Since we only use 26 possible characters, we can use bucket sort to sort s and sort t
        # Then we just check if the two sorted arrays are similar

        return self.bucketSort(s) == self.bucketSort(t)

    def bucketSort(self, s: str) -> list[str]:
        array = [0] * 26
        for char in s:
            array[ord(char) - ord("a")] += 1

        result = []
        for index in range(len(array)):
            frequency = array[index]
            for _ in range(frequency):
                result.append(chr(ord("a") + index))

        return result

    # Time: O(n), since we iterate over each item for bucket sort
    # Space: O(1), since bucket sort uses 26 slots, which is constant
