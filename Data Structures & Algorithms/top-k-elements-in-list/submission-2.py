from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = dict()
        bucket = [[] for i in range(len(nums) + 1)]
        res = []

        for n in nums:
            if n in count:
                count[n] += 1
            else:
                count[n] = 1

        for key, occurrence in count.items():
            bucket[occurrence].append(key)

        for i in range(len(bucket) - 1, 0, -1):
            for elem in bucket[i]:
                    res.append(elem)
                    if len(res) == k:
                        return res

            


    def topKFrequentBruteForce(self, nums: List[int], k: int) -> List[int]:
        count = dict()
        res = []
        for n in nums:
            if n in count:
                count[n] += 1
            else:
                count[n] = 1
        
        values = list(count.values())
        values = sorted(values, reverse=True)[:k]

        for key in count:
            if count[key] in values:
                res.append(key)
            if len(res) == k:
                break
        
        return res
            
        


