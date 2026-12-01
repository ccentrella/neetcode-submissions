class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # First, sort the array
        nums.sort()

        # Then, perform two sum on each item
        triplets = set()
        for index in range(len(nums) - 2):
            left, right = index + 1, len(nums) - 1
            while left < right:
                if nums[index] + nums[left] + nums[right] > 0:
                    right -= 1
                elif nums[index] + nums[left] + nums[right] < 0:
                    left += 1
                else:
                    triplets.add(tuple(sorted([nums[index], nums[left], nums[right]])))
                    left += 1
                    right -= 1

        return [[index, left, right] for index, left, right in triplets]