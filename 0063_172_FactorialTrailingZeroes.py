"""
https://leetcode.com/problems/factorial-trailing-zeroes/description/?envType=study-plan-v2&envId=top-interview-150

172. Factorial Trailing Zeroes

Given an integer n, return the number of trailing zeroes in n!.

Note that n! = n * (n - 1) * (n - 2) * ... * 3 * 2 * 1.

 

Example 1:

Input: n = 3
Output: 0
Explanation: 3! = 6, no trailing zero.
Example 2:

Input: n = 5
Output: 1
Explanation: 5! = 120, one trailing zero.
Example 3:

Input: n = 0
Output: 0
 

Constraints:

0 <= n <= 104
 

Follow up: Could you write a solution that works in logarithmic time complexity?
"""

class Solution:
    def trailingZeroes(self, n: int) -> int:
        
        """
        1
        1
        2
        6 = 2 x 3
        24 = 2^3 x 3
        120 = 2^3 x 3 x 5
        720 = 2^4 x 3^2 x 5
        5040 = 2^4 x 3^2 x 5 x 7
        40320 = 2^7 x 3^2 x 5 x 7
        362880 = 2^7 x 3^4 x 5 x 7
        3628800 = 2^8 x 3^4 x 5^2 x 7


        0    ,1,2,3,4,5   ,6,7,8,9
        [0-9],x,5,x,5,2|4 ,5,x,5,x 

        Ah!!! like '25', only one number can have multiple five's.
        """

        # cnt = 0
        # for i in range(1, n + 1):
        #     if i % 5 == 0:
        #         tmp = i
        #         while tmp % 5 == 0 and tmp >= 5:
        #             cnt += 1
        #             tmp = tmp // 5
        
        # return cnt


        # Better solution!
        cnt = 0
        divider = 5
        while n // divider >= 1:
            cnt += n // divider
            divider *= 5
        
        return cnt
