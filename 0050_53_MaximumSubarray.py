"""
https://leetcode.com/problems/maximum-subarray/description/?envType=study-plan-v2&envId=top-interview-150

53. Maximum Subarray

Given an integer array nums, find the subarray with the largest sum, and return its sum.

 

Example 1:

Input: nums = [-2,1,-3,4,-1,2,1,-5,4]
Output: 6
Explanation: The subarray [4,-1,2,1] has the largest sum 6.
Example 2:

Input: nums = [1]
Output: 1
Explanation: The subarray [1] has the largest sum 1.
Example 3:

Input: nums = [5,4,-1,7,8]
Output: 23
Explanation: The subarray [5,4,-1,7,8] has the largest sum 23.
 

Constraints:

1 <= nums.length <= 105
-104 <= nums[i] <= 104
 

Follow up: If you have figured out the O(n) solution, try coding another solution using the divide and conquer approach, which is more subtle.
"""


class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        prefix_sums = []

        for num in nums:
            if len(prefix_sums) == 0:
                prefix_sums.append(num)
            else:
                prefix_sums.append((num + prefix_sums[-1]))
        
        mn_prefix_sum = 0
        mx = None
        for prefix_sum in prefix_sums:
            mx = max(mx, prefix_sum - mn_prefix_sum) if mx is not None else prefix_sum - mn_prefix_sum
            mn_prefix_sum = min(mn_prefix_sum, prefix_sum)
        
        return mx


