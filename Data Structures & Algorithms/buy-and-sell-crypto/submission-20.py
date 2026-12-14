class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        L, R = 0, 1
        maxProfit = 0

        while R < len(prices):

            if prices[L] < prices[R]:
                currProfit = prices[R] - prices[L]
                maxProfit = max(maxProfit, currProfit)
            else:
                L = R
            
            R += 1

        
        return maxProfit


            


        