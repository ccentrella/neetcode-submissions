class Solution:
    def climbStairs(self, n: int) -> int:
        second_last, last = 1, 1
        for index in range(1, n):
            temp = last
            last = last + second_last
            second_last = temp

        return last