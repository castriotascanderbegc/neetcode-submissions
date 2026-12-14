import heapq
class Solution: 
    def minimumSpanningTree(self, n: int, edges: List[List[int]]) -> int:
        ### Setup ###

        # given edges, we first build our adjacency list to traverse the graph
        adj = {}
        
        # vertices are labeled from 0 to n - 1
        for i in range(n):
            adj[i] = []
        
        # populate the adjacency list
        # n1: src node, n2: dst node, w: weight for src to dst path
        for n1, n2, w in edges:
            adj[n1].append([n2, w])
            adj[n2].append([n1, w])

        ### Prim's Algorithm starts practically here ###

        # initialize our MinHeap, <weight, n1, n2>
        minHeap = []
        for neighbor, weight in adj[0]:
            heapq.heappush(minHeap, [weight, 0, neighbor])
        
        
        visit = set()   # define visited HashSet -> this is importat to avoid cycles, and keep track of nodes visited
        mst = []        # define minimum spanning tree

        # add first node to visited set
        visit.add(0)
        res = 0
        while len(visit) < n:
            if not minHeap:
                return -1
            # pop the edge from n1 to n2 with minimum weight
            weight, n1, n2 = heapq.heappop(minHeap)

            # if n2 already been visited, skip it
            if n2 in visit:
                continue

            # if n2 has not been visited, start to build MST one edge at a time
            mst.append([n1, n2])
            res += weight
            visit.add(n2)   # add dst to visited

            # loop over all neighbord of popped node, i.e. n2
            for neighbor, weight in adj[n2]:
                # if neighbor has not been visited yet, add to our MinHeap
                if neighbor not in visit:
                    heapq.heappush(minHeap, [weight, n2, neighbor])
            
        return res if res > 0 else -1