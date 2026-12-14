class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxLength = 0

        if len(s) > 0:
            window = set()

            L = 0

            for R in range(len(s)):
                while s[R] in window:
                    window.remove(s[L])
                    L += 1
                window.add(s[R])
                maxLength = max(maxLength, R - L + 1)
        
        return maxLength
        

