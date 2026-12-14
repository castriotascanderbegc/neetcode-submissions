class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        if not nums: return 0
        # initialize our maximum to the first elem in the array
        maxSum = nums[0]

        # set our running sum initially to 0
        currSum = 0

        # iterate over the given array
        for n in nums:
            # if previous number added to the running sum made it negative, reset it to 0
            currSum = max(currSum, 0)

            # add current number to the running sum
            currSum += n

            # update the max
            maxSum = max(maxSum, currSum)

        return maxSum
