from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = dict()
        bucket = [None] * (len(nums) + 1)
        res = []

        for n in nums:
            if n in count:
                count[n] += 1
            else:
                count[n] = 1
    
        for key in count:
            index = count[key]
            if bucket[index] is None:
                bucket[index] = [key]
            else:
                bucket[index].append(key)

        print(bucket)
        
        for i in range(len(bucket) - 1, -1, -1):
            if bucket[i]:
                for elem in bucket[i]:
                    if len(res) == k:
                        break
                    res.append(elem)        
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
            
        


