class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        frequencies = dict()
        res = 0

        L = 0
        for R in range(len(s)):
            frequencies[s[R]] = 1 + frequencies.get(s[R], 0)

            while (R - L + 1) - max(frequencies.values()) > k:
                frequencies[s[L]] -= 1
                L += 1

            res = max(res, R - L + 1)
        return res
    
    def characterReplacementOptimal(self, s: str, k: int) -> int:
        frequencies = dict()
        res = 0

        L = 0
        maxF = 0
        for R in range(len(s)):
            frequencies[s[R]] = 1 + frequencies.get(s[R], 0)
            maxF = (maxF, frequencies[s[R]])

            while (R - L + 1) - maxF > k:
                frequncies[s[L]] -= 1
                L += 1

            res = max(res, R - L + 1)
        
        return res




        