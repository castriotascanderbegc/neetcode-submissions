class Solution:
    def isValid(self, s: str) -> bool:
        # s is a string of open/closing brackets
        # scan through the input string s
        # keep a stack to monitor open and closing brackets
        stack = []
        for bracket in s:
            # if it is an open bracket let's push in the stack
            if bracket == '(' or bracket == '[' or bracket == '{':
                stack.append(bracket)
            else:
                # did we push something in the stack already?
                if len(stack):
                    # if it a closing bracket, let's pop from the stack
                    # if we popped, we need to make sure LIFO is valid, Last IN == First OUT
                    firstOut = stack.pop()
                    if firstOut == '(' and bracket != ')':
                        return False
                    if firstOut == '[' and bracket != ']':
                        return False
                    if firstOut == '{' and bracket != '}':
                        return False
                # edge case where we are starting with a string with already closing brackets
                else:
                    return False
        return len(stack) == 0