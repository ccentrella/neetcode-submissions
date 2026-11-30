class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # Three options
        # Brute force: O(n^2), not covering here
        # Hash map (O(n))

        differences = {}
        for index in range(len(nums)):
            diff = target - nums[index]
            if diff in differences:
                return [differences[diff], index]

            differences[nums[index]] = index

        # If we reach here, there is no solution
        return -1