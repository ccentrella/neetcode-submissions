class Solution:
    def ladderLength(self, beginWord: str, endWord: str, wordList: List[str]) -> int:
        # BFS, level order
        # Check each transformation where level is number of transformations
        # Repeat until we have a valid word

        # Avoid comparisons by creating buckets
        buckets = self.createBuckets(wordList)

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

                for index in range(len(item)):
                    key = item[:index] + "*" + item[index + 1:]
                    for word in buckets[key]:
                        queue.append(word)

            count += 1

        # If loop ends, doesn't exist
        return 0

    def createBuckets(self, wordList):
        buckets = defaultdict(set)
        for word in wordList:
            for index in range(len(word)):
                key = "".join(["*" if j == index else char for j, char in enumerate(word)])
                buckets[key].add(word)

        return buckets
