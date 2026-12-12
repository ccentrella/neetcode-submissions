class PrefixTreeNode:
    def __init__(self):
        self.children = {}
        self.is_word = False

class WordDictionary:

    def __init__(self):
        self.root = PrefixTreeNode()

    def addWord(self, word: str) -> None:
        curr = self.root
        for char in word:
            if char not in curr.children:
                curr.children[char] = PrefixTreeNode()
            curr = curr.children[char]

        # Now set true since this is a word
        curr.is_word = True

    def search(self, word: str) -> bool:

        def recursive_search(word, curr):
            for index, char in enumerate(word):
                if char != "." and char not in curr.children:
                    return False
                elif char != ".":
                    curr = curr.children[char]
                    continue

                # If we reach here, it is a pain
                # Must check all 26 possible combinations recursively
                return any(recursive_search(chr(ord("a") + offset) + word[index+1:], curr) for offset in range(26))

            # Once we reach here, just check last character
            return curr.is_word

        return recursive_search(word, self.root)

