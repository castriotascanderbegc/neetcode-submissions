class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        # to solve the question we can first calculate the following:
        # calculate prefix
        # calculate postfix
        # the res at index i will be prefix[i - 1] * postfix[i + 1]

        n = len(nums)
        res, pref, post = [0] * n, [0] * n, [0] * n

        # set first elem of prefix and last elem of postfix to 1
        pref[0] = post[n - 1] = 1

        # calculate prefix
        for i in range(1, n):
            pref[i] = nums[i - 1] * pref[i - 1]
        
        # calculate postfix
        for i in range(n - 2, -1, -1):
            post[i] = nums[i + 1] * post[i + 1]

        
        # calculate the result multiplying prefix and postfix at each index i
        for i in range(n):
            res[i] = pref[i] * post[i]
        
        # return the res
        return res