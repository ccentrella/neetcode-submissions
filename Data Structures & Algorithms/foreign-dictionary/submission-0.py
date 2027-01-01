class Solution:
    def foreignDictionary(self, words: List[str]) -> str:
        # Invalid if prefix comes after word OR if there is a cycle
        # Use three color DFS to detect cycle
        # Because the graph may not be connected, we need to run DFS from each node

        # First, build the graph
        adjacency_list = { character: set() for word in words for character in word }

        for index in range(len(words) - 1):
            prev_word, next_word = words[index], words[index + 1]
            min_length = min(len(prev_word), len(next_word))

            # Confirm there are no invalid prefixes
            if prev_word[:min_length] == next_word[:min_length] and len(prev_word) > len(next_word):
                return ""

            # Otherwise add character that breaks tie
            for index in range(min_length):
                if prev_word[index] != next_word[index]:
                    adjacency_list[prev_word[index]].add(next_word[index])
                    break

        # Now, perform dfs
        visited = {}
        result = []
        for character in adjacency_list:
            # If there is ever a cycle, return true
            if self.dfs(character, adjacency_list, visited, result):
                return ""

        return "".join(reversed(result))

    def dfs(self, character, adjacency_list, visited, result):

        if character in visited:
            return visited[character]

        # True means the character is being visited right now
        visited[character] = True
        for edge in adjacency_list[character]:
            if self.dfs(edge, adjacency_list, visited, result):
                return True

        result.append(character)
        visited[character] = False

        return False