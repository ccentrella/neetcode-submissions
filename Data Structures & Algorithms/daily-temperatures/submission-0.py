class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        stack = []
        output = [0] * len(temperatures)
        for index, temperature in enumerate(temperatures):

            # First, see if this temperature is warmer than existing temperatures
            while stack and stack[-1][0] < temperature:
                last_temperature, last_index = stack.pop()
                output[last_index] = index - last_index

            # Then add temperature to the stack
            stack.append((temperature, index))

        return output