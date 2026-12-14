class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        
        res = 0
        numSet = set([i for i in range(0, len(nums) + 1)])

        for n in nums:
            numSet.remove(n)
        for n in numSet:
            res = n
        
        return n
        
        

