"""
    Implement Dijkstra's shortest path algorithm.

    Q: Given a weighted, directed graph, and a starting vertex, return the shortest distance from the starting vertex to every vertex in the graph.

    Input:

        n - the number of vertices in the graph, where (2 <= n <= 100). Each vertex is labeled from 0 to n - 1.
        edges - a list of tuples, each representing a directed edge in the form (u, v, w), where u is the source vertex, v is the destination vertex, and w is the weight of the edge, where (1 <= w <= 10).
        src - the source vertex from which to start the algorithm, where (0 <= src < n).
        
        Note: If a vertex is unreachable from the source vertex, the shortest path distance for the unreachable vertex should be -1.

"""


import heapq
class Solution:
    def shortestPath(self, n: int, edges: List[List[int]], src: int) -> Dict[int, int]:

        adj = {}

        for i in range(n):
            adj[i] = []

        
        for u, v, w, in edges:
            adj[u].append([v, w]) 

        
        shortest = {}
        minHeap = [[0, src]]

        while minHeap:
            w1, n1 = heapq.heappop(minHeap)
            if n1 in shortest:
                continue
            shortest[n1] = w1

            for n2, w2 in adj[n1]:
                if n2 not in shortest:
                    heapq.heappush(minHeap, [w1 + w2, n2])
        
        for i in range(n):
            if i not in shortest:
                shortest[i] = -1

        return shortest
