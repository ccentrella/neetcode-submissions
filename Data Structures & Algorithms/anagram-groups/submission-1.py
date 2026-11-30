class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # One option is to sort each of these using bucket sort, then group together

        result = {}
        for str in strs:
            result.setdefault(self.bucketSort(str), []).append(str)

        return list(result.values())

    def bucketSort(self, s: str) -> str:
        buckets = [0] * 26
        for char in s:
            buckets[ord(char) - ord("a")] += 1

        output = []
        for index in range(len(buckets)):
            frequency = buckets[index]
            for _ in range(frequency):
                output.append(chr(ord("a") + index))

        return "".join(output)