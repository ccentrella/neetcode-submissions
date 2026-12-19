class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # Check for cycle
        # Perform dfs on each node and check for cycle via visited array

        # First, find all prerequisites for course
        catalog = {}
        for course, prerequisite in prerequisites:
            if course not in catalog:
                catalog[course] = []
            if prerequisite not in catalog:
                catalog[prerequisite] = []
            
            catalog[course].append(prerequisite)

        # Now check each course
        visited = set()
        for course in catalog:
            if not self.dfs(course, catalog, visited):
                return False

        # If we reach here, it is valid
        return True
        
    def dfs(self, course, catalog, visited):

        # If course already appears, we have a cycle
        if course in visited:
            return False

        # Otherwise, process and traverse all remaining prerequisites for this course
        visited.add(course)
        for prerequisite in catalog[course]:
            if not self.dfs(prerequisite, catalog, visited):
                return False
        visited.remove(course)

        # Once we check all courses, we can remove dependencies from array and return True
        catalog[course] = []
        return True