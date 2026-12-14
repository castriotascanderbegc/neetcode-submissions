from collections import defaultdict
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        # if length of the two given string is different, we can immediately return False
        if len(s) != len(t): return False

        # initialize two dictionaries to count the frequences of their characters
        s_dict, t_dict = defaultdict(int), defaultdict(int)

        for i in range(len(s)):
            s_dict[s[i]] += 1
            t_dict[t[i]] += 1
        
        # check whether the two dictionaries are equal
        return s_dict == t_dict