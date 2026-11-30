class Solution:

    def encode(self, strs: List[str]) -> str:
        # Need to keep track of length of each string, so it can be used as a separator
        # We will store length at beginning of each string, then a hash # symbol
        # Once we count the length after the hash symbol, then we are guaranteed that this is a new string
        # This approach prevents us from needing to worry about a string that contains our separator as input,
        # even if it is includes digits, because we will skip all characters until the next string

        result = ""
        for string in strs:
            length = str(len(string))
            result += f"{length}#{string}"

        return result


    def decode(self, s: str) -> List[str]:

        result = []
        i = 0
        while i < len(s):
            separator_i = s.find("#", i)
            length_str = s[i:separator_i]
            length = int(length_str)

            string = s[separator_i + 1 : separator_i + 1 + length]
            result.append(string)

            i = separator_i + 1 + length

        return result
        