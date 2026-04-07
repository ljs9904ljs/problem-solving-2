"""
https://leetcode.com/problems/evaluate-reverse-polish-notation/description/?envType=study-plan-v2&envId=top-interview-150

150. Evaluate Reverse Polish Notation

You are given an array of strings tokens that represents an arithmetic expression in a Reverse Polish Notation.

Evaluate the expression. Return an integer that represents the value of the expression.

Note that:

The valid operators are '+', '-', '*', and '/'.
Each operand may be an integer or another expression.
The division between two integers always truncates toward zero.
There will not be any division by zero.
The input represents a valid arithmetic expression in a reverse polish notation.
The answer and all the intermediate calculations can be represented in a 32-bit integer.
 

Example 1:

Input: tokens = ["2","1","+","3","*"]
Output: 9
Explanation: ((2 + 1) * 3) = 9
Example 2:

Input: tokens = ["4","13","5","/","+"]
Output: 6
Explanation: (4 + (13 / 5)) = 6
Example 3:

Input: tokens = ["10","6","9","3","+","-11","*","/","*","17","+","5","+"]
Output: 22
Explanation: ((10 * (6 / ((9 + 3) * -11))) + 17) + 5
= ((10 * (6 / (12 * -11))) + 17) + 5
= ((10 * (6 / -132)) + 17) + 5
= ((10 * 0) + 17) + 5
= (0 + 17) + 5
= 17 + 5
= 22
 

Constraints:

1 <= tokens.length <= 104
tokens[i] is either an operator: "+", "-", "*", or "/", or an integer in the range [-200, 200].

"""

import math

class Solution:
    def evalRPN(self, tokens: List[str]) -> int:

        s = []

        operators = ["+", "-", "*", "/"]

        for token in tokens:
            if token in operators:
                op2 = int(s.pop())
                op1 = int(s.pop())

                if token == "+":
                    s.append(op1 + op2)
                elif token == "-":
                    s.append(op1 - op2)
                elif token == "*":
                    s.append(op1 * op2)
                elif token == "/":
                    # 6 // -132 == -1 이라고 나온다. 그래서 int(6 / -132) 혹은 math.trunc(6 / -132)를 사용해야 한다.
                    s.append(math.trunc(op1 / op2))
                    # s.append(int(op1 / op2))
                else:
                    # Cannot be reached.
                    pass
            else:
                s.append(token)
        
        return int(s.pop())