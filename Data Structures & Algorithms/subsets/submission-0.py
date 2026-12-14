class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        currSubset, subsets = [], []
        self.helper(0, nums, currSubset, subsets)
        return subsets

    def helper(self, i: int, nums: List[int], currSubset: List[int], subsets: List[List[int]]) -> None:
        if i >= len(nums):
            subsets.append(currSubset.copy())
            return
        
        currSubset.append(nums[i])
        self.helper(i + 1, nums, currSubset, subsets)
        currSubset.pop()

        self.helper(i + 1, nums, currSubset, subsets)
    
