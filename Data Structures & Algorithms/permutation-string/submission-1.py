"""
    Q: Permutation in String

    You are given two strings s1 and s2.

    Return true if s2 contains a permutation of s1, or false otherwise. That means if a permutation of s1 exists as a substring of s2, then return true.

    Both strings only contain lowercase letters.
"""
class Solution:
    """
        The idea here is to use a HashMap to count the frequencies of each character in string s1.
        We can then use a sliding window technique on string s2 with a fixed window size equal to the length of string s1.
        To track the current window, we maintain a running frequency count of characters in s2. This count represents the chars in the current window. 
        At each step, if the frequency count matches that of s1, we return true.
    """
    def checkInclusion(self, s1: str, s2: str) -> bool:
        """
        s1_count = dict()
        for c in s1:
            s1_count[c] = 1 + s1_count.get(c, 0)
        
        target = len(s1)
        for i in range(len(s2)):
            s2_count, curr = dict(), 0
            for j in range(i, len(s2)):
                s2_count[s2[j]] = 1 + s2_count.get(s2[j], 0)
                if s1_count.get(s2[j], 0) < s2_count[s2[j]]:
                    break
                if s1_count.get(s2[j], 0) == s2_count[s2[j]]:
                    curr += 1
                if curr == target:
                    return True
        return False
        """
        count1 = {}
        for c in s1:
            count1[c] = 1 + count1.get(c, 0)
        
        need = len(count1)
        for i in range(len(s2)):
            count2, cur = {}, 0
            for j in range(i, len(s2)):
                count2[s2[j]] = 1 + count2.get(s2[j], 0)
                if count1.get(s2[j], 0) < count2[s2[j]]:
                    break
                if count1.get(s2[j], 0) == count2[s2[j]]:
                    cur += 1
                if cur == need:
                    return True
        return False


                
