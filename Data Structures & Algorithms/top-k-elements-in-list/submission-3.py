from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency_map = defaultdict(int)
        for n in nums:
            frequency_map[n] += 1
        
        vals = sorted(frequency_map.items(), key=lambda x:x[1], reverse=True)[:k]
        res = []
        for val, freq in vals:
            res.append(val)
        
        return res
        