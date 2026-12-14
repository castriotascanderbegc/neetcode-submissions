class Solution:
    def climbStairs(self, n: int) -> int:
        if n == 1 or n == 2:
            return n
        prev = self.climbStairs(n - 1)
        prevPrev = self.climbStairs(n - 2)
        return prev + prevPrev
        