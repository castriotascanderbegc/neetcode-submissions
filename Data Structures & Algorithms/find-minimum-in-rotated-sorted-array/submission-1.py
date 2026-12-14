class Solution:
    def findMin(self, nums: List[int]) -> int:
        low, high = 0, len(nums) - 1
        currMin = float("inf")

        while low < high:
            mid = low + (high - low) // 2 
            currMin = min(nums[mid], currMin)

            if nums[mid] > nums[high]:
                low = mid + 1
            else:
                high = mid - 1
        
        return min(nums[low], currMin)