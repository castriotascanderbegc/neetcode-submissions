class Solution:
    def topologicalSort(self, n: int, edges: List[List[int]]) -> List[int]:
        adj = {}
        for i in range(n):
            adj[i] = []
        for u, v in edges:
            adj[u].append(v)
        
        topSort = []
        visited = set()
        path  = set()

        for i in range(n):
            self.dfs(i, adj, visited, path, topSort)
        
        topSort.reverse()
        return topSort if topSort else []
    
    def dfs(self, src, adj, visited, path, topSort):
        if src in visited:
            return True
        if src in path:
            return False    # is a cycle
        
        path.add(src)

        for neighbor in adj[src]:
            if not self.dfs(neighbor, adj, visited, path, topSort):
                return False    # a cycle is detected
        
        path.remove(src)
        visited.add(src)
        topSort.append(src)

        return True # no cycle detected
    