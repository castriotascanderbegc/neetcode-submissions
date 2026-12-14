"""
    Q: Given two integers a and b, return the sum of the two integers without using the + and - operators.
"""
class Solution:
    def getSum(self, a: int, b: int) -> int:
        # 32 bit mask in hexadecimal
        mask = 0xffffffff

        # Repeat until our carry is equal to 0 
        while (b & mask) != 0:
            # calcuate the a + b carry
            carry = (a & b) << 1

            # calculate a + b without carry
            a = (a ^ b)

            # update b to the carry
            b = carry

        return (a & mask) if b > 0 else a
        