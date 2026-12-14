class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums: return 0
        elem = set()
        starting = []

        for n in nums:
            elem.add(n)

        for e in elem:
            if e - 1 not in elem:
                starting.append(e)

        longestSequence = 1 
        count = 1

        print("starting: ", starting)

        for start in starting:
            print("start: ", start)
            for i in range(1, len(elem)):
                print("i: ", i)
                if start + i in elem:
                    elem.remove(start + i)
                    print("start + i; ", start + i)
                    count += 1
                    longestSequence = max(longestSequence, count)
                    print("longestSubsequence: ", longestSequence)
                else:
                    count = 1
                    break

                #longestSequence = max(longestSequence, count)
        
        return longestSequence

                


        