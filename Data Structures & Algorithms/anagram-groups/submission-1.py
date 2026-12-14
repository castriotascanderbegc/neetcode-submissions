class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        stringMap = defaultdict(list)
        res = []

        for word in strs:
            sorted_word = "".join(sorted(word))    
            stringMap[sorted_word].append(word)
        
        return stringMap.values()
        