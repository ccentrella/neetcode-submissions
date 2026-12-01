class Solution:
    def trap(self, height: List[int]) -> int:
        # Rain water can only be trapped in between two spaces that have one or more spaces on both sides with a wall
        # Similar to previous problem insofar that we must take the minimum of the wall
        # For each item in height, we must find the wall height on both sides that is greater than the item and take the minimum to determine if that height can hold any wayer
        # The tricky part is that the wall doesn't have to be directly adjacent

        # There can't be any water on the edges
        # Create array for left and right that shows the outermost max wall height for a given cell
        left_height = [height[0]] + [0] * (len(height) - 1)
        right_height = [0] * (len(height) - 1) + [height[-1]]

        left, right = 1, len(height) - 2
        for _ in range(len(height) - 1):
            left_height[left] = max(left_height[left-1], height[left])
            right_height[right] = max(right_height[right+1], height[right])
            left += 1
            right -= 1

        total_capacity = 0
        for index, height in enumerate(height):
            min_wall = min(left_height[index], right_height[index])
            cell_capacity = min_wall - height
            total_capacity += cell_capacity

        return total_capacity