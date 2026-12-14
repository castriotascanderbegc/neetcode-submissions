class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        M, N = m, n
        visited = set()

        def dfs(i, j):
            if (i < 0 or i >= M or j < 0 or j >= N or
                (i, j) in visited):
                return 0
            
            if i == M - 1 and j == N - 1:
                return 1

            count = 0

            visited.add((i, j))

            count += dfs(i + 1, j)
            count += dfs(i, j + 1)

            visited.remove((i, j))

            return count


        return dfs(0, 0)
