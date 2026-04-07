"""
https://leetcode.com/problems/permutations/description/?envType=study-plan-v2&envId=top-interview-150

46. Permutations

Given an array nums of distinct integers, return all the possible permutations. You can return the answer in any order.

 

Example 1:

Input: nums = [1,2,3]
Output: [[1,2,3],[1,3,2],[2,1,3],[2,3,1],[3,1,2],[3,2,1]]
Example 2:

Input: nums = [0,1]
Output: [[0,1],[1,0]]
Example 3:

Input: nums = [1]
Output: [[1]]
 

Constraints:

1 <= nums.length <= 6
-10 <= nums[i] <= 10
All the integers of nums are unique.
"""


class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        
        result = []

        def pick(candidates: list[int], part: list[int]):
            if len(part) == len(nums):
                result.append(part)
            
            for i in range(len(candidates)):
                pick(candidates[:i] + candidates[i+1:], part + [candidates[i]])

        
        pick(nums, [])

        return result