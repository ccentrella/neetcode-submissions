class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        length = len(nums)
        slow, fast = 0, 0
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
        
            # Guaranteed to happen give problem constraint
            if nums[slow] == nums[fast]:
                break

        # Once we find cycle now we repeat with a second slow pointer
        slow_2 = 0
        while nums[slow] != nums[slow_2]:
            slow = nums[slow]
            slow_2 = nums[slow_2]
        
        return nums[slow]