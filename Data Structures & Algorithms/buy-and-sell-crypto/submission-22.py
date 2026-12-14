class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # we want a left pointer with a low value
        # we want a right pointer with a high value
        l = 0
        maxProfit = 0
        for r in range(1, len(prices)):
            profit = prices[r] - prices[l]
            maxProfit = max(maxProfit, profit)
            if prices[l] > prices[r]:
                l = r
        return maxProfit