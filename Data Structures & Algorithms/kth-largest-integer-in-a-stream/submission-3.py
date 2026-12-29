class KthLargest:
    def __init__():
        self.heap = []
        self.k = 0

    def __init__(self, k: int, nums: List[int]):
        # First heapify, then pop smallest elements until length is k
        self.heap = nums
        self.k = k
        heapq.heapify(self.heap)
        while len(self.heap) > k:
            heapq.heappop(self.heap)

    def add(self, val: int) -> int:
        # First, push and pop the (k + 1)th largest
        heapq.heappush(self.heap, val)

        # Only pop if heap is overfilled 
        if len(self.heap) > self.k:
            heapq.heappop(self.heap)

        return self.heap[0]
        
