class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = {}

        def dfs(src):
            if src in visited:
                return True
            if src in path:
                return False    # cycle
            path.add(src)
            for nei in adj[src]:
                if not dfs(nei):
                    return False       # cycle

            path.remove(src)
            visited.add(src)
            return True

        for i in range(numCourses):
            adj[i] = []
        
        for u, v in prerequisites:
            adj[u].append(v)

        visited = set()
        path = set()

        for i in range(numCourses):
            if not dfs(i):
                return False
        
        return True