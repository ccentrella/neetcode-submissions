class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        # Hold elements in stack through each iteration
        # If right item is less than left keep popping from stack
        # Update max area
        # Pop from stack at end

        stack = []
        max_area = 0
        for index, height in enumerate(heights):
            start = index
            while stack and stack[-1][1] > heights[index]:
                item_index, item_height = stack.pop()
                area = (index - item_index) * item_height
                max_area = max(max_area, area)
                start = item_index

            # The start of this can go back to all items that were bigger than current
            stack.append((start, height))

        # Now pop remaining items
        while stack:
            end_index = len(heights)
            index, height = stack.pop()
            area = (end_index - index) * height
            max_area = max(max_area, area)

        return max_area