class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # We can easily solve this in linear time
        # Add up count of elements to determine index or indexes that we need
        # Then until we get there, have one pointer for array 1 and one pointer for array 2
        # Keep finding the lowest one, then return that

        # Median index for odd number; for even average this with median_index - 1
        median_index = (len(nums1) + len(nums2)) // 2
        last_median, median = -1, -1
        len_1, len_2 = len(nums1), len(nums2)
        i, j = 0, 0
        for index in range(median_index + 1):
            last_median = median
            if i < len_1 and j < len_2 and nums1[i] <= nums2[j]:
                median = nums1[i]
                i += 1
            elif i < len_1 and j < len_2:
                median = nums2[j]
                j += 1
            elif i < len_1:
                median = nums1[i]
                i += 1
            else:
                median = nums2[j]
                j += 1

        return median if (len_1 + len_2) % 2 == 1 else (last_median + median) / 2