class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        # BFS, level order
        # Check each transformation where level is number of transformations
        # Repeat until we have a valid word

        # Save length here to save time
        length = len(beginWord)

        queue = deque([beginWord])
        count = 1 # The begin word is the first word in the chain
        visited = set()
        while queue:
            for _ in range(len(queue)):
                item = queue.popleft()

                # Skip if already visited to avoid cycle
                if item in visited:
                    continue

                # Add if valid
                if item == endWord:
                    return count

                # Process
                visited.add(item)

                for word in wordList:
                    if self.isValid(length, item, word):
                        queue.append(word)
            count += 1

        # If loop ends, doesn't exist
        return 0

    def isValid(self, length, sourceWord, destinationWord):

        numWrong = sum([sourceWord[index] != destinationWord[index]
            for index in range(length)])

        return numWrong <= 1