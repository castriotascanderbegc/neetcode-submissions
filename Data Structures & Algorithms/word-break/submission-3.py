"""
    Q: Word Break

    Given a string s and a dictionary of strings wordDict, return true if s can be segmented into a space-separated sequence of dictionary words.
    You are allowed to reuse words in the dictionary an unlimited number of times. You may assume all dictionary words are unique.
"""
class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        cache = {
            len(s): True
        }
        def dfs(i):
            if i in cache:
                return cache[i]
            for word in wordDict:
                if ((i + len(word)) <= len(s) and 
                s[i: i + len(word)] == word):
                    if dfs(i + len(word)):
                        cache[i] = True
                        return True
            cache[i] = False
            return False
            
        return dfs(0)

