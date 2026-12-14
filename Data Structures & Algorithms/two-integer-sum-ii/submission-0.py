class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        # initialize left and right pointers 
        L, R = 0, len(numbers) - 1

        # repeat until pointers cross each other 
        while L < R:
            # if sum is greater than target, decrement R 
            if numbers[L] + numbers[R] > target:
                R -= 1
            # if sum is smaller than targer, increment L  
            elif numbers[L] + numbers[R] < target:
                L += 1
            # sum is equal to targer, we found our solution
            else:
                # indices are 1-indexed, i.e. starting at index 1
                return [L + 1, R + 1]