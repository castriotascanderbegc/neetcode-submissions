class Solution:
    def longestCommonSubsequenceRecursion(self, text1: str, text2: str) -> int:
        count = 0
        def dfs(i1, i2):
            # base case
            if (i1 == len(text1) or i2 == len(text2)):
                return 0
            # if chars are equal, move both pointers
            if text1[i1] == text2[i2]:
                return 1 + dfs(i1 + 1, i2 + 1)
            # if chars are not equal, explore both paths
            else:
                return max(dfs(i1 + 1, i2), dfs(i1, i2 + 1))
            return count
        count = dfs(0,0)
        return count
    
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        count = 0
        N, M = len(text1), len(text2)
        memo = [[-1] * M for _ in range(N)]
        def dfs(i1, i2, memo):
            # base case
            if (i1 == len(text1) or i2 == len(text2)):
                return 0
            
            if memo[i1][i2] != -1:
                return memo[i1][i2]
            
            # if chars are equal, move both pointers
            if text1[i1] == text2[i2]:
                memo[i1][i2] = 1 + dfs(i1 + 1, i2 + 1, memo)

            # if chars are not equal, explore both paths
            else:
                memo[i1][i2] = max(dfs(i1 + 1, i2, memo), dfs(i1, i2 + 1, memo))
            
            return memo[i1][i2]
        
        count = dfs(0,0, memo)
        return count
    
