class Solution:
    def maxArea(self, heights: List[int]) -> int:
        L, R = 0, len(heights) - 1
        maxWater = 0
        while L < R:
            currWater = (R - L) * min(heights[R], heights[L])
            maxWater = max(maxWater, currWater)

            if heights[R] < heights[L]:
                R -= 1
            else:
                L += 1
        
        return maxWater


