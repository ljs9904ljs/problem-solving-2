"""
https://leetcode.com/problems/climbing-stairs/description/?envType=study-plan-v2&envId=top-interview-150

70. Climbing Stairs

You are climbing a staircase. It takes n steps to reach the top.

Each time you can either climb 1 or 2 steps. In how many distinct ways can you climb to the top?

 

Example 1:

Input: n = 2
Output: 2
Explanation: There are two ways to climb to the top.
1. 1 step + 1 step
2. 2 steps
Example 2:

Input: n = 3
Output: 3
Explanation: There are three ways to climb to the top.
1. 1 step + 1 step + 1 step
2. 1 step + 2 steps
3. 2 steps + 1 step
 

Constraints:

1 <= n <= 45
"""


class Solution:
    def climbStairs(self, n: int) -> int:
        
        # n == 1 -> 1
        # n == 2 -> 2
        # n == 3 -> 3
        # n == 4 -> f(n-2) + f(n-1) = 2 + 3 = 5

        cache = [-1] * (n + 5)
        cache[1] = 1
        cache[2] = 2

        def fn(num: int) -> int:
            if cache[num] != -1:
                return cache[num]

            if num >= 3:
                cache[num] = fn(num - 2) + fn(num - 1)
                return cache[num]
            else:
                if num == 1:
                    return 1
                else: # num == 2
                    return 2
        
        return fn(n)