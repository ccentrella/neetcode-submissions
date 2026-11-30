class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # Save everything in hashset, then reiterate over this
        seen = set()
        for num in nums:
            seen.add(num)

        # Now iterate over set and continue only if this is the start of a new sequence
        # Works because we don't repeat this multiple times, bc we only start when the sequence is new
        max_value = 0
        for num in nums:
            if (num - 1) in seen:
                continue

            sequence_length = 1
            index = 1
            while (num + index) in seen:
                sequence_length += 1
                index += 1

            max_value = max(max_value, sequence_length)

        return max_value