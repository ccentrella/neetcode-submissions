class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # Median is total number of elements of both arrays, then middle index
        # The trick to this problem is that we have to combine the two arrays somehow
        # Or at least figure out what the middle would be of the combined arrays
        # We can't just get median from both separately, because they might be different sizes

        # We can easily solve this in linear time
        # Add up count of elements to determine index or indexes that we need
        # Then until we get there, have one pointer for array 1 and one pointer for array 2
        # Keep finding the lowest one, then return that

        # Median index for odd number; for even average this with median_index - 1

        median_index = (len(nums1) + len(nums2)) // 2

        last_median, median = -1, -1
        index = 0
        left_1 = 0
        left_2 = 0
        while index <= median_index and left_1 < len(nums1) and left_2 < len(nums2):
            last_median = median
            if nums1[left_1] <= nums2[left_2]:
                median = nums1[left_1]
                left_1 += 1
            else:
                median = nums2[left_2]
                left_2 += 1
            index += 1

        while index <= median_index and left_1 < len(nums1):
            last_median = median
            median = nums1[left_1]
            left_1 += 1
            index += 1

        while index <= median_index and left_2 < len(nums2):
            last_median = median
            median = nums2[left_2]
            left_2 += 1
            index += 1

        return (last_median + median) / 2 if (len(nums1) + len(nums2)) % 2 == 0 else median

