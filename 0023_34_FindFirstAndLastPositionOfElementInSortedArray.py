"""
https://leetcode.com/problems/find-first-and-last-position-of-element-in-sorted-array/description/?envType=study-plan-v2&envId=top-interview-150

34. Find First and Last Position of Element in Sorted Array

Given an array of integers nums sorted in non-decreasing order, find the starting and ending position of a given target value.

If target is not found in the array, return [-1, -1].

You must write an algorithm with O(log n) runtime complexity.

 

Example 1:

Input: nums = [5,7,7,8,8,10], target = 8
Output: [3,4]
Example 2:

Input: nums = [5,7,7,8,8,10], target = 6
Output: [-1,-1]
Example 3:

Input: nums = [], target = 0
Output: [-1,-1]
 

Constraints:

0 <= nums.length <= 105
-109 <= nums[i] <= 109
nums is a non-decreasing array.
-109 <= target <= 109
"""

from bisect import bisect_left, bisect_right


class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        
        # def binary_search_first(arr: list[int], v: int) -> int:
        #     pos = bisect_left(arr, v)
        #     return pos if pos < len(arr) and arr[pos] == v else -1
        
        
        # def binary_search_last(arr: list[int], v: int) -> int:
        #     pos = bisect_right(arr, v)
        #     return (pos - 1) if 0 <= (pos - 1) < len(arr) and arr[pos - 1] == v else -1


        # return [binary_search_first(nums, target), binary_search_last(nums, target)]
        
        def _binary_search_any_position(arr: list[int], v: int) -> int:
            l = 0
            r = len(arr) - 1

            while l <= r:
                mid = (l + r) // 2

                if arr[mid] == v:
                    return mid
                elif arr[mid] > v:
                    r = mid - 1
                else:
                    l = mid + 1
            
            return -1


        def binary_search_first(arr: list[int], v: int) -> int:
            pos = _binary_search_any_position(arr, v)
            if pos == -1:
                return -1
            
            i = pos
            while 0 <= (i - 1) < len(arr) and arr[i - 1] == v:
                i -= 1
            
            return i


        def binary_search_last(arr: list[int], v: int) -> int:
            pos = _binary_search_any_position(arr, v)
            if pos == -1:
                return -1
            
            j = pos
            while 0 <= (j + 1) < len(arr) and arr[j + 1] == v:
                j += 1
            
            return j


        return [binary_search_first(nums, target), binary_search_last(nums, target)]