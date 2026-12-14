class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        L = 0
        maxProfit = 0

        for R in range(1, len(prices)):

            if prices[L] > prices[R]:
                L += 1
            else:
                currProfit = prices[R] - prices[L]
                maxProfit = max(maxProfit, currProfit)
        
        currMin = prices[L]
        for i in range(L, len(prices)):
            if prices[i] < currMin:
                currMin = prices[i]

        maxProfit = max(maxProfit, prices[len(prices) - 1] - currMin)

        return maxProfit


            


        