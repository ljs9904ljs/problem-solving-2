"""
https://leetcode.com/problems/basic-calculator/description/?envType=study-plan-v2&envId=top-interview-150

224. Basic Calculator

Given a string s representing a valid expression, implement a basic calculator to evaluate it, and return the result of the evaluation.

Note: You are not allowed to use any built-in function which evaluates strings as mathematical expressions, such as eval().

 

Example 1:

Input: s = "1 + 1"
Output: 2
Example 2:

Input: s = " 2-1 + 2 "
Output: 3
Example 3:

Input: s = "(1+(4+5+2)-3)+(6+8)"
Output: 23
 

Constraints:

1 <= s.length <= 3 * 105
s consists of digits, '+', '-', '(', ')', and ' '.
s represents a valid expression.
'+' is not used as a unary operation (i.e., "+1" and "+(2 + 3)" is invalid).
'-' could be used as a unary operation (i.e., "-1" and "-(2 + 3)" is valid).
There will be no two consecutive operators in the input.
Every number and running calculation will fit in a signed 32-bit integer.
"""

class Solution:
    def calculate(self, s: str) -> int:

        """
        '+', '-', ')' 를 만나면 여태껏 모아온 수를 sign을 반영하여 더해준다.
        '(' 를 만나면 지금까지 계산해둔 값을 stack에 임시로 저장해둔다. 
        그리고 sign도 저장해둠으로써 나중에 괄호 안의 연산 결과가 sign에 따라 달라질 수 있도록 한다.
        
        """

        stack = []
        number = 0
        sign = 1
        result = 0

        for c in s:
            if c.isdigit():
                number = number * 10 + int(c)
            elif c == "+":
                result += (number * sign)
                number = 0
                sign = 1
            elif c == "-":
                result += (number * sign)
                number = 0
                sign = -1
            elif c == "(":
                stack.append((result, sign) )
                result = 0
                sign = 1
            elif c == ")":
                result += (number * sign)
                number = 0
                sign = 1

                _result, _sign = stack.pop()
                result *= _sign
                result += _result
        
        if number != 0:
            result += (number * sign)
        
        return result
