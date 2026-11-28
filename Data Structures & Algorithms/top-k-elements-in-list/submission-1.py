class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # First make a hashmap with count for each num
        map = {}
        for num in nums:
            map[num] = map.get(num, 0) + 1

        # Now we just have to find the top k items
        array = [[value, key] for key, value in map.items()]
        array.sort()

        # Get last few items
        result = []
        while len(result) < k:
            frequency, value = array.pop()
            result.append(value)

        return result
