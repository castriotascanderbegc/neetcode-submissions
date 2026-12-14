class Solution:
    def climbStairsRecursively(self, n: int) -> int:
        # base cases
        # if we have either 1 or 2 steps, we can step with either 1 or 2 ways 
        if n == 1 or n == 2:
            return n
        
        # our results will be the sum of the 2 previous 
        prev = self.climbStairs(n - 1)
        prevPrev = self.climbStairs(n - 2)
        return prev + prevPrev

    def climbStairs(self, n: int) -> int:
        if n <= 3:
            return n
        
        n1, n2 = 2, 3
        for i in range(4, n + 1):
            temp = n1 + n2
            n1 = n2
            n2 = temp
        return n2
        