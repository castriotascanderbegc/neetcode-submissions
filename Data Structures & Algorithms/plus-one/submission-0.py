class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:
        digit_to_str = "".join([str(d) for d in digits])
        digit_plus_one = int(digit_to_str) + 1
        return list(str(digit_plus_one)) 
        