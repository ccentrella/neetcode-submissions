class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        map = {}
        for num in nums:
            map[num] = map.get(num, 0) + 1

        heap = []
        for key, value in map.items():
            heapq.heappush(heap, (value, key))

        # Start adding items to result once heap is no longer larger than k
        # Otherwise, just ignore it
        result = []
        while len(heap) > 0:
            item = heapq.heappop(heap)
            if len(heap) < k:
                result.append(item[1])

        return result