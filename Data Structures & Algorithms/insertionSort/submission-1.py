# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        # To store intermediate results
        results = []
        # Loop through the array of Pair
        for i in range(len(pairs)):
            j = i - 1
            # Keep swapping current key to the left if smaller than its left neighbor 
            while j >= 0 and pairs[j + 1].key < pairs[j].key:
                # swap
                # pairs[j], pairs[j + 1] = pairs[j + 1], pairs[j]
                temp = pairs[j + 1]
                pairs[j + 1] = pairs[j]
                pairs[j] = temp
                j -= 1

            # Clone and save entire state of the array at this point
            # pairs is an object that we are continously modifying  
            results.append(pairs[:])     
        return results
        