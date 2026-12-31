class Solution:
    def rob(self, nums: List[int]) -> int:

        previous, last = 0, nums[0]
        for index in range(1, len(nums)):
            temp = last
            last = max(temp, nums[index] + previous)
            previous = temp

        return max(last, previous)