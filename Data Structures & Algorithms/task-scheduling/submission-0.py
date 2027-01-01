class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # First, populate heap based on counts
        ready = [-count for count in Counter(tasks).values()]
        heapq.heapify(ready)

        # Now use cooling queue and time
        cooling = deque()
        time = 0
        while ready or cooling:
            # Increment time
            time += 1

            # First, pop latest item
            # Append to cooling for additional items, delayed by n cycles
            if ready:
                count = heapq.heappop(ready) + 1

                # Now append to cooling if applicable
                if count:
                    cooling.append((count, time + n))

            # Now process from cooling by adding to ready
            # If not equal to time, then we have to wait
            if cooling and cooling[0][1] == time:
                item, _ = cooling.popleft()
                heapq.heappush(ready, item)
                    
        return time
