class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        # Brute force: Store elements in hashmap and count max each time

        map = {}
        result = []
        
        left = 0
        for right in range(len(nums)):
            map[nums[right]] = map.get(nums[right], 0) + 1

            # Slide window if full
            if right - left + 1 > k:
                map[nums[left]] -= 1
                if map[nums[left]] == 0:
                    del map[nums[left]]
                left += 1

            # Now calculate max
            if right - left + 1 == k:
                max_value = max(map.keys())
                result.append(max_value)

        return result