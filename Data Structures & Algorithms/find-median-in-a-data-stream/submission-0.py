class MedianFinder:

    def __init__(self):
        # Small is max heap, so use -1
        self.small_heap = []
        self.large_heap = []

    def addNum(self, num: int) -> None:
        # First, add to small/large heap depending on size
        # Then swap if either heap is more than 1 larger
        if self.large_heap and num > self.large_heap[0]:
            heapq.heappush(self.large_heap, num)
        else:
            heapq.heappush(self.small_heap, -1 * num)

        # Now swap if necessary
        if len(self.small_heap) - len(self.large_heap) > 1:
            item = -1 * heapq.heappop(self.small_heap)
            heapq.heappush(self.large_heap, item)
        elif len(self.large_heap) - len(self.small_heap) > 1:
            item = heapq.heappop(self.large_heap)
            heapq.heappush(self.small_heap, -1 * item)

    def findMedian(self) -> float:
        # If either heap is larger, return value of larger one
        # Otherwise, add both and divide by 2

        if len(self.small_heap) > len(self.large_heap):
            return -1 * self.small_heap[0]
        elif len(self.large_heap) > len(self.small_heap):
            return self.large_heap[0]
        else:
            median_left = -1 * self.small_heap[0]
            median_right = self.large_heap[0]
            
            return (median_left + median_right) / 2