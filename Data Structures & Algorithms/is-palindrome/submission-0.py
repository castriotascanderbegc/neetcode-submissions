import re
class Solution:
    def isPalindrome(self, s: str) -> bool:
        # remove white spaces and make string all lowercase
        array = ''.join(char.lower() for char in s if char.isalnum())
        #re.sub(r'[^a-zA-Z0-9]', '', s)
        
        # initialize left and right pointers
        L, R = 0, len(array) - 1

        # repeat loop until pointers cross each other
        while L < R:
            # check whether elem at L matches elem at R
            if array[L] != array[R]:
                # if no, array is not a palindrome
                return False

            # if so, increment L and decrement R
            L += 1
            R -= 1

        # all elem have been checked, the array is a palindrome  
        return True