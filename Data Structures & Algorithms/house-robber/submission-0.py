class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) <= 2:
            return max(nums)
        
        dp = [0, 0]
        for n in nums:
            tmp = max(n + dp[0], dp[1])
            dp[0] = dp[1]
            dp[1] = tmp
        
        return dp[1]

        
