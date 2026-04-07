"""
https://leetcode.com/problems/generate-parentheses/?envType=study-plan-v2&envId=top-interview-150

22. Generate Parentheses


Given n pairs of parentheses, write a function to generate all combinations of well-formed parentheses.

 

Example 1:

Input: n = 3
Output: ["((()))","(()())","(())()","()(())","()()()"]
Example 2:

Input: n = 1
Output: ["()"]
 

Constraints:

1 <= n <= 8

"""

class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        
        """
        n == 1 -> "()"
        n == 2 -> "(())", "()()"
        n == 3 -> "((()))", "(())()", "()(())", "()()()", "(()())"

        s -> (s)s
        s -> epsilon
        
        i.e.) s -> (s)s | epsilon
        """

        def gen(times: int) -> list[str]:
            if times == 0:
                return [""]
            if times == 1:
                return ["()"]

            result = set()

            for i in range(times):
                for i_gen in gen(i):
                    for remaining_gen in gen(times - i - 1):
                        result.add(f"({i_gen}){remaining_gen}")
            
            return list(result)

        "(())(())"
        return gen(n)




