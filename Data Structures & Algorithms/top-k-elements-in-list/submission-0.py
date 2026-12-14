from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = dict()
        res = []
        # O(n)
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
            
        


