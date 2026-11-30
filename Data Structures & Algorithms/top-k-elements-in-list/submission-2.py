class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # Bucket sort solution
        # First, count frequencies in hashmap
        map = {}
        for num in nums:
            map[num] = map.get(num, 0) + 1

        # Now use bucket sort to determine number of items in each bucket
        buckets = [[] for _ in range(len(nums) + 1)]
        for key, value in map.items():
            buckets[value].append(key)

        # Finally: Start with highest count bucket and keep appending until we reach k
        # Intentionally exclude index 0, since this will be 1-index based
        results = []
        for index in range(len(buckets) - 1, 0, -1):
            for key in buckets[index]:
                results.append(key)

                # Now ensure we still need to keep finding top frequency
                if len(results) == k:
                    return results