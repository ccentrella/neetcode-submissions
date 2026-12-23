class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # Cannot use union find here, because it is a directed graph
        # Use three color DFS, where visiting state uses set and visited state is reflected by setting array to empty

        # First create adjacency list
        catalog = {key:[] for key in range(numCourses)}
        for course, prerequisite in prerequisites:
            catalog[course].append(prerequisite)

        # Now perform DFS starting on each course
        # If our DFS ever fails, there is a cycle so exit early
        result = []
        visited = set()
        cycle = set()
        for course in catalog:
            if not self.dfs(course, catalog, cycle, visited, result):
                return []

        return result

    def dfs(self, course, catalog, cycle, visited, result):

        # If there is cycle, exit early
        if course in cycle:
            return False

        # If already visited, exit early so we dont append twice
        if course in visited:
            return True

        # Process
        cycle.add(course)
        visited.add(course)
        for prerequisite in catalog[course]:
            if not self.dfs(prerequisite, catalog, cycle, visited, result):
                return False
        cycle.remove(course)

        # Needed for Course Schedule II: Append course
        result.append(course)

        return True
