class Solution:
    def trap(self, height: List[int]) -> int:
        max_water = 0
        for i in range(1, len(height) - 1):
            # find the max height on the left of i
            left = max(height[:i])
            # find the max height on the right of i
            right = max(height[i+1:])
            # calculate the amount of water by taking the min between the two maximum and subtracting the current height
            curr_water = min(left, right) - height[i]
            # make sure we are not taking a negative amount of water
            curr_water = max(curr_water, 0)
            # add current water to max amount of water calculated so far
            max_water += curr_water
        
        return max_water