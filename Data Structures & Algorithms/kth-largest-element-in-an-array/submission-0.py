class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        # Use min heap of size k
        # First, heapify
        heapq.heapify(nums)

        # Remove additional elements
        while len(nums) > k:
            heapq.heappop(nums)

        # Now return the root element
        return nums[0]