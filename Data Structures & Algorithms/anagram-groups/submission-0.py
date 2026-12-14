class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        stringMap = dict()
        res = []

        for word in strs:
            sorted_word = "".join(sorted(word))
            if sorted_word in stringMap:
                stringMap[sorted_word].append(word)
            else:
                stringMap[sorted_word] = [word]
        
        for word in stringMap:
            res.append(stringMap[word])
        
        return res
        