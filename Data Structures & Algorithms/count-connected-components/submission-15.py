from collections import defaultdict

# DFS type: Recursive DFS on an undirected graph using an adjacency list and a visited set.
class Solution:
    def countComponents(self, n: int, edges: list[list[int]]) -> int:
        # Step 1: Build the adjacency list by adding each edge in both directions.
        graph = defaultdict(list)
        for a, b in edges:
            graph[a].append(b)
            graph[b].append(a)

        visited = set()
        components = 0

        # Step 2: Mark this node as visited, then explore each unvisited neighbor.
        def dfs(node):
            visited.add(node)
            for neighbor in graph[node]:
                if neighbor not in visited:
                    dfs(neighbor)

        # Step 3: Check every node, including nodes with no edges.
        for node in range(n):
            # An unvisited node starts a new group. Count it, then mark the whole group.
            if node not in visited:
                components += 1
                dfs(node)

        return components

# Runtime: O(V + E) — Visit each node once and check each edge from both ends.
# Space: O(V + E) — Store the adjacency list, visited set, and DFS call stack.
# Mental cue: Add edges both ways → find an unvisited node → count one group → DFS marks the group.