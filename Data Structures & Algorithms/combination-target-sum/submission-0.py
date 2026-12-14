class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res, currComb = [], []

        def helper(i, currComb, total):
            if total == target:
                res.append(currComb.copy())
                return

            if i >= len(nums) or total > target:
                return
            
            currComb.append(nums[i])
            helper(i, currComb, total + nums[i])
            currComb.pop()

            helper(i + 1, currComb, total )
            
        helper(0, currComb, 0)
        return res