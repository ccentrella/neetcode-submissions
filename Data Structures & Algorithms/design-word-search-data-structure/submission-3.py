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

                remaining = word[index + 1:]
                return any(recursive_search(char + remaining, curr) for char in curr.children)

            # Once we reach here, just check last character
            return curr.is_word

        return recursive_search(word, self.root)

