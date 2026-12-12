from collections import defaultdict, deque

# BFS Type: Topological Sort (Kahn's Algorithm)
# Data Structures: Adjacency list, indegree array, and queue.

class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:

        # Step 1: Build the directed graph and count prerequisites for each course.
        graph = defaultdict(list)
        indegree = [0] * numCourses

        for course, prereq in prerequisites:
            graph[prereq].append(course)
            indegree[course] += 1

        # Step 2: Add all courses with zero prerequisites to the queue.
        queue = deque()
        for course in range(numCourses):
            if indegree[course] == 0:
                queue.append(course)

        # Step 3: Complete courses and reduce their neighbors' remaining prerequisites.
        completed = 0

        while queue:
            course = queue.popleft()
            completed += 1

            for neighbor in graph[course]:
                indegree[neighbor] -= 1

                # If all prerequisites are completed, I can take this course.
                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        # Step 4: If I completed every course, there is no cycle.
        return completed == numCourses

# Runtime: O(V + E) — Process each course and prerequisite edge once during BFS.
# Space: O(V + E) — Store the adjacency list, indegree array, and queue.
# Mental cue: Build graph and count prerequisites → Queue zero indegrees
# → Complete courses and reduce prerequisites → Check if all courses finished.