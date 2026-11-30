class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
         # Hashmap
         # index: count

         # Once we arrive at an item, we will check if the previous item is in the map
         # If so, we will check its value and append 1 to it, to get current count for this
         # Else, just add this as 1
         # We will also store a max variable that we will check on each iteration

        # First: Sort the array
        nums.sort()

        # Now find consecutive sequences using hashmap
        max_value = 0
        map = {}
        for num in nums:
            previous = map.get(num - 1, 0)
            map[num] = previous + 1
            max_value = max(max_value, previous + 1)

        return max_value