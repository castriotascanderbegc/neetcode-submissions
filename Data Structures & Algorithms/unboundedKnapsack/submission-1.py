class Solution:
    def maximumProfit(self, profit: List[int], weight: List[int], capacity: int) -> int:
        N, M = len(profit), capacity
        cache = [[-1] * (M + 1) for _ in range(N)]
        return self.memoization(0, cache, profit, weight, capacity)
    
    def memoization(self, i, cache, profit, weight, capacity):
        if i == len(profit):
            return 0
        if cache[i][capacity] != -1:
            return cache[i][capacity]

        # decide to skip the current item i
        cache[i][capacity] = self.memoization(i + 1, cache, profit, weight, capacity)

        # decide to include the current item i
        newCap = capacity - weight[i]

        if newCap >= 0:
            # compute current profit
            # we can choose item i an unlimited number of times
            p = profit[i] + self.memoization(i, cache, profit, weight, newCap)

            # compute maxProfit
            cache[i][capacity] = max(cache[i][capacity], p)
        

        return cache[i][capacity]

