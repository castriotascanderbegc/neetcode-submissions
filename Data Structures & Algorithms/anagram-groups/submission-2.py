class Solution:
    def groupAnagramsBruteForce(self, strs: List[str]) -> List[List[str]]:
        anagramsMap = defaultdict(list)
        for word in strs:
            sorted_word = "".join(sorted(word))    
            anagramsMap[sorted_word].append(word)
        
        return anagramsMap.values()
    
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        anagramsMap = defaultdict(list)
        for word in strs:
            count = [0] * 26
            for char in word:
                count[ord(char) - ord("a")] += 1
            
            anagramsMap[tuple(count)].append(word)

        return anagramsMap.values()

        