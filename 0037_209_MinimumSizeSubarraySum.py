"""
https://leetcode.com/problems/minimum-size-subarray-sum/description/?envType=study-plan-v2&envId=top-interview-150

209. Minimum Size Subarray Sum

Given an array of positive integers nums and a positive integer target, return the minimal length of a subarray whose sum is greater than or equal to target. If there is no such subarray, return 0 instead.

 

Example 1:

Input: target = 7, nums = [2,3,1,2,4,3]
Output: 2
Explanation: The subarray [4,3] has the minimal length under the problem constraint.
Example 2:

Input: target = 4, nums = [1,4,4]
Output: 1
Example 3:

Input: target = 11, nums = [1,1,1,1,1,1,1,1]
Output: 0
 

Constraints:

1 <= target <= 109
1 <= nums.length <= 105
1 <= nums[i] <= 104
 

Follow up: If you have figured out the O(n) solution, try coding another solution of which the time complexity is O(n log(n)).
"""

class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        

        prefix_sums = [0] * len(nums)

        for i in range(len(nums)):
            prefix_sums[i] = nums[i] + (prefix_sums[i - 1] if 0 <= i - 1 < len(nums) else 0)
        
        def subarr_sum(i: int, j: int) -> int:
            return prefix_sums[j] - (prefix_sums[i - 1] if (0 <= i - 1 < len(prefix_sums)) else 0)

        # binary search를 통해서 찾고 싶은 값을 최소 길이 값이라고 하자.
        # l, r, mid 모두 길이 값이다. 이 길이일 때 target 이상인 subarray를 만들 수 있을까? 라는 점을 검사하며 l, r, mid를 조절한다.
        def check(length: int) -> bool:
            if length <= 0:
                return False

            i = 0
            j = i + length - 1

            while j <= len(nums) - 1:
                if subarr_sum(i, j) >= target:
                    return True

                i += 1
                j += 1

            return False

        if sum(nums) < target:
            return 0

        l = 0
        r = len(nums)

        INF = 10**5 + 5
        checker = INF

        while l <= r:
            mid = (l + r) // 2

            if check(mid):
                checker = min(checker, mid)
                r = mid - 1
            else:
                l = mid + 1

        return 0 if checker == INF else checker