class Solution:
    def rob(self, nums: List[int]) -> int:
        def calculateRob(nums):
            rob1, rob2 = 0,0
            for n in nums:
                tmp = max(n + rob1, rob2)               
                rob1 = rob2                             
                rob2 = tmp
            return rob2

        return max(nums[0], calculateRob(nums[:-1]), calculateRob(nums[1:]))