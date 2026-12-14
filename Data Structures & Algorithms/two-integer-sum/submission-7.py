class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        # create a number, index pair
        indexMap = {}

        # iterate through the nums array once
        for i, n in enumerate(nums):
            # if complement, i.e. the second number that adds up to the target is already in the HashMap, we found our solution 
            if target - n in indexMap:
                # return the indices
                return [indexMap[target - n], i]
            
            # if not present yet, add the number in our HashMap
            indexMap[n] = i


