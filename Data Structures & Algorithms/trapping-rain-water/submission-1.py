class Solution:
    def trap(self, height: List[int]) -> int:
        # Rain water can only be trapped in between two spaces that have one or more spaces on both sides with a wall
        # Similar to previous problem insofar that we must take the minimum of the wall
        # For each item in height, we must find the wall height on both sides that is greater than the item and take the minimum to determine if that height can hold any wayer
        # The tricky part is that the wall doesn't have to be directly adjacent

        # There can't be any water on the edges
        # Create array that shows the outermost max wall height for a given cell

        # First, iterate over it for left
        # Then, repeat again for right and use min function
        min_height = [height[0]] + [0] * (len(height) - 1)
        for index in range(1, len(height)):
            min_height[index] = max(height[index], min_height[index-1])
        
        min_height[-1] = min(height[-1], min_height[-1])
        for index in range(len(height) -2, -1, -1):
            min_height[index] = min(max(height[index], min_height[index+1]), min_height[index])

        total_capacity = 0
        for index, height in enumerate(height):
            cell_capacity = min_height[index] - height
            total_capacity += cell_capacity

        return total_capacity