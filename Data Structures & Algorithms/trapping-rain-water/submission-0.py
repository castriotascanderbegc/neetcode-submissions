class Solution:
    def trap(self, height: List[int]) -> int:
        result = 0
        for i in range(len(height) - 1):
            if i == 0:
                continue
            left = height[:i]
            right = height[i + 1:]

            curr_elev = min(max(left), max(right)) - height[i]

            curr_elev = max(curr_elev, 0)

            result += curr_elev
        
        return result

        