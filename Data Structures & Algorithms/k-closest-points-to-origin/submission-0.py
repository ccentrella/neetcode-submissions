class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        # Save closest points in max heap of size k, then pop all items except k items
        # What is left will be the three least farthest, aka closest
        points = [[-math.sqrt(x**2 + y**2), x, y] for x, y in points]
        heapq.heapify(points)

        # Pop all items except for k to get k closest
        while len(points) > k:
            heapq.heappop(points)

        # Now pop closest items to get result
        return [[x,y] for d,x,y in points]
        

            