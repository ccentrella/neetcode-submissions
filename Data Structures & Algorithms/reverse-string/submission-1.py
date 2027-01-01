class Solution:
    def reverseString(self, s: List[str]) -> None:
        """
        Do not return anything, modify s in-place instead.
        """
        
        array = []
        for index in range(len(s) -1, -1, -1):
            array.append(s[index])

        for index in range(len(s)):
            s[index] = array[index]