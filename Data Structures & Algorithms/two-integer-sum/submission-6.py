class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        indexMap = {}

        for i in range(len(nums)):
            if nums[i] not in indexMap:
                indexMap[nums[i]] = i
            else:
                # if a duplicate num
                prevIndex = indexMap[nums[i]]
                indexMap[nums[i]] = (prevIndex, i)
        print(indexMap)
        for k in indexMap:
            if target - k in indexMap:
                print("target - k:", target - k)
                print("k: ", k)
                if isinstance(indexMap[target - k], tuple):
                    return [indexMap[target - k][0], indexMap[target - k][1]]
                if indexMap[k] != indexMap[target - k]:
                    return [indexMap[k], indexMap[target - k]] if indexMap[k] < indexMap[target - k] else [indexMap[target - k], indexMap[k]]



