class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        
        rob1, rob2 = 0,0
        for n in nums[:-1]:
            tmp = max(n + rob1, rob2)               
            rob1 = rob2                             
            rob2 = tmp

        rob3, rob4 = 0,0
        for n in nums[1:]:
            tmp = max(n + rob3, rob4)
            rob3 = rob4
            rob4 = tmp

        return max(rob2, rob4)