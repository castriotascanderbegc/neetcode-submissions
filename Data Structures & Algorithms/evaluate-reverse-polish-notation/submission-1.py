"""
    Q: Evaluate Reverse Polish Notation

    You are given an array of strings tokens that represents a valid arithmetic expression in Reverse Polish Notation.

    Return the integer that represents the evaluation of the expression.

    The operands may be integers or the results of other operations.
    The operators include '+', '-', '*', and '/'.
    Assume that division between integers always truncates toward zero.

"""

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        operators = set(["*", "-", "+", "/"])
        res = 0
        for token in tokens:
            if token not in operators:
                stack.append(int(token))
            else:
                rightOperand = stack.pop() 
                leftOperand = stack.pop()
                
                if token == "*":
                    curr_res = leftOperand * rightOperand
                elif token == "-":
                    curr_res = leftOperand  - rightOperand
                elif token == "+":
                    curr_res = leftOperand + rightOperand
                else:
                    curr_res = int(leftOperand / rightOperand)
                
                stack.append(curr_res)
                
        return stack.pop()


