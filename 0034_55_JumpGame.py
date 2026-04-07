"""
https://leetcode.com/problems/jump-game/description/?envType=study-plan-v2&envId=top-interview-150

55. Jump Game

You are given an integer array nums. You are initially positioned at the array's first index, and each element in the array represents your maximum jump length at that position.

Return true if you can reach the last index, or false otherwise.

 

Example 1:

Input: nums = [2,3,1,1,4]
Output: true
Explanation: Jump 1 step from index 0 to 1, then 3 steps to the last index.
Example 2:

Input: nums = [3,2,1,0,4]
Output: false
Explanation: You will always arrive at index 3 no matter what. Its maximum jump length is 0, which makes it impossible to reach the last index.
 

Constraints:

1 <= nums.length <= 104
0 <= nums[i] <= 105
"""


from collections import deque


class Solution:
    def canJump(self, nums: List[int]) -> bool:
        """
        This solution can be passed but it's too slow (5.8s ???)
        """

        # cache = [None] * (len(nums) + 5)

        # def dp(n: int) -> bool:
        #     if n == 0:
        #         return True

        #     if cache[n] is not None:
        #         return cache[n]
            
        #     for i in range(0, n):
        #         if (i + nums[i] >= n) and dp(i):
        #             cache[n] = True
        #             return True
            
        #     cache[n] = False
        #     return False
        
        # return dp(len(nums) - 1)

        cur_oil = 0

        for new_oil in nums[:len(nums) - 1]:
            if cur_oil < 0:
                return False

            if new_oil > cur_oil:
                cur_oil = new_oil
            
            cur_oil -= 1

        return cur_oil >= 0



