"""
https://leetcode.com/problems/maximum-sum-circular-subarray/description/?envType=study-plan-v2&envId=top-interview-150

918. Maximum Sum Circular Subarray

Given a circular integer array nums of length n, return the maximum possible sum of a non-empty subarray of nums.

A circular array means the end of the array connects to the beginning of the array. Formally, the next element of nums[i] is nums[(i + 1) % n] and the previous element of nums[i] is nums[(i - 1 + n) % n].

A subarray may only include each element of the fixed buffer nums at most once. Formally, for a subarray nums[i], nums[i + 1], ..., nums[j], there does not exist i <= k1, k2 <= j with k1 % n == k2 % n.

 

Example 1:

Input: nums = [1,-2,3,-2]
Output: 3
Explanation: Subarray [3] has maximum sum 3.
Example 2:

Input: nums = [5,-3,5]
Output: 10
Explanation: Subarray [5,5] has maximum sum 5 + 5 = 10.
Example 3:

Input: nums = [-3,-2,-3]
Output: -2
Explanation: Subarray [-2] has maximum sum -2.
 

Constraints:

n == nums.length
1 <= n <= 3 * 104
-3 * 104 <= nums[i] <= 3 * 104
"""

class Solution:
    def maxSubarraySumCircular(self, nums: List[int]) -> int:
        # Let's think that we find a minimum possible sum in not-circular array.
        # And then substract it from sum(nums) -> This is the maximum possible sum in circular array.
            # This approach can't cover the case which looks like [----++++------]. "++++" is the max-subarray part. Because we don't care about detached min-subarray, that case can't be covered. So, we separatly use original max-subarray algorithm in not-circular array. And then compare two values except for empty-subarray.

        prefix_sums = []
        for num in nums:
            if len(prefix_sums) == 0:
                prefix_sums.append(num)
            else:
                prefix_sums.append((num + prefix_sums[-1]))
        
        INF = 10**5 + 5
        max_prefix_sum = 0
        min_possible_sum = INF

        for prefix_sum in prefix_sums:
            min_possible_sum = min(min_possible_sum, (prefix_sum - max_prefix_sum))
            max_prefix_sum = max(max_prefix_sum, prefix_sum)
        
        mn = 0
        max_possible_sum = -INF
        for prefix_sum in prefix_sums:
            max_possible_sum = max(max_possible_sum, (prefix_sum - mn))
            mn = min(mn, prefix_sum)

        return max(max_possible_sum, sum(nums) - min_possible_sum) if (sum(nums) - min_possible_sum) != 0 else max_possible_sum

