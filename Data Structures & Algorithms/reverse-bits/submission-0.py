class Solution:
    def reverseBits(self, n: int) -> int:
        res = 0
        pos = 1
        while n:
            res += (n & 1) << (32 - pos)
            n = n >> 1
            pos += 1
        return res