class Solution:
    def rob(self, nums: List[int]) -> int:
        # Same as first problem, except this problem has a cycle
        # Solve House Robber 1 by excluding both elements

        # If there is only one item, there is no cycle
        if len(nums) == 1:
            return nums[0]

        # Otherwise, perform twice and get max
        return max(
            self.robRange(nums, 0, len(nums) - 1),
            self.robRange(nums, 1, len(nums))
        )

    def robRange(self, nums, start, end):
        previous, last = 0, 0
        for index in range(start, end):
            temp = max(previous + nums[index], last)
            previous = last
            last = temp
        return last
        