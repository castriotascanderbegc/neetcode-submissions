class Graph:
    
    def __init__(self):
        self.adjList = {}

    def addEdge(self, src: int, dst: int) -> None:
        if src not in self.adjList:
            self.adjList[src] = set()
        if dst not in self.adjList:
            self.adjList[dst] = set()
        self.adjList[src].add(dst)


    def removeEdge(self, src: int, dst: int) -> bool:
        if not src in self.adjList or not dst in self.adjList:
            return False
        self.adjList[src].remove(dst)
        return True

    def hasPath(self, src: int, dst: int) -> bool:
        def dfs(node, target, adjList, visit) -> bool:
            if node == target:
                return True
            visit.add(node)
            for neighbor in adjList[node]:
                if neighbor not in visit:
                    if dfs(neighbor, target, adjList, visit):
                        return True
            return False
            
    
        return dfs(src, dst, self.adjList, set())

