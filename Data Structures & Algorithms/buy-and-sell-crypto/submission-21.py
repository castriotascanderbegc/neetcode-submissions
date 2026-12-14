class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        L = 0
        maxProfit = 0

        for R in range(1, len(prices)):

            if prices[L] < prices[R]:
                currProfit = prices[R] - prices[L]
                maxProfit = max(maxProfit, currProfit)
            else:
                L = R
                
        return maxProfit


            


        