from collections import defaultdict, deque

# BFS Type: Topological Sort (Kahn's Algorithm)
# Data Structures: Adjacency List + Indegree Array + Queue

class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:

        # Step 1: Build the directed graph and count each course's prerequisites.
        graph = defaultdict(list)
        indegree = [0] * numCourses

        for course, prereq in prerequisites:
            graph[prereq].append(course)
            indegree[course] += 1

        # Step 2: Queue all courses with zero prerequisites.
        queue = deque()
        for course in range(numCourses):
            if indegree[course] == 0:
                queue.append(course)

        # Step 3: Process courses in topological order using BFS.
        completed = 0

        while queue:
            # Take the next course whose prerequisites are all satisfied.
            course = queue.popleft()
            completed += 1

            # Reduce the remaining prerequisites for each neighboring course.
            for neighbor in graph[course]:
                indegree[neighbor] -= 1

                # Once its indegree reaches zero, the course is ready to take.
                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        # Step 4: If every course is completed, there is no cycle.
        return completed == numCourses

# Runtime: O(V + E) — Visit each course and process each prerequisite edge at most once during BFS.
# Space: O(V + E) — Store the adjacency list, indegree array, and queue.
# Mental cue: Build graph and count prerequisites → Queue zero indegrees
# → Process in topological order and reduce counts → Check if all courses finished.