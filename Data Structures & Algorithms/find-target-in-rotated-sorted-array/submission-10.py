class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low, high = 0, len(nums) - 1            # initialize low and high pointers 
        
        # pass through the array until pointers cross
        while low <= high:
            # calculate the mid point index
            mid = low + (high - low) // 2 

            if nums[low] == target:
                    return low
            
            if nums[high] == target:
                    return high

            # if current number at the middle is greater than number at the end
            # minimum will be toward the right part of mid 
            if nums[mid] > target:
                if low + 1 < len(nums) and nums[low + 1] < nums[low]:
                    low = low + 1
                else:
                    low = mid + 1           # update low pointer
            elif nums[mid] < target:
                # minimum will be toward the left part of mid
                high = mid - 1          # update low pointer
            else:
                return mid
        return -1
        