class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # Cannot use union find here, because it is a directed graph
        # Use three color DFS, where visiting state uses set and visited state is reflected by setting array to empty

        # First create adjacency list
        self.catalog = {key:[] for key in range(numCourses)}
        for course, prerequisite in prerequisites:
            self.catalog[course].append(prerequisite)

        # Now perform DFS starting on each course
        # If our DFS ever fails, there is a cycle so exit early
        self.result = []
        self.state = [0] * numCourses
        for course in self.catalog:
            if not self.dfs(course):
                return []

        return self.result

    def dfs(self, course):

        # If there is cycle, exit early
        if self.state[course] == 1:
            return False

        # If already visited, exit early so we dont append twice
        if self.state[course] == 2:
            return True

        # Process
        self.state[course] = 1
        for prerequisite in self.catalog[course]:
            if not self.dfs(prerequisite):
                return False
        self.state[course] = 2

        # Needed for Course Schedule II: Append course
        self.result.append(course)

        return True
