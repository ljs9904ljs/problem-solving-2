"""
https://leetcode.com/problems/minimum-path-sum/description/?envType=study-plan-v2&envId=top-interview-150

64. Minimum Path Sum

Given a m x n grid filled with non-negative numbers, find a path from top left to bottom right, which minimizes the sum of all numbers along its path.

Note: You can only move either down or right at any point in time.

 

Example 1:


Input: grid = [[1,3,1],[1,5,1],[4,2,1]]
Output: 7
Explanation: Because the path 1 → 3 → 1 → 1 → 1 minimizes the sum.
Example 2:

Input: grid = [[1,2,3],[4,5,6]]
Output: 12
 

Constraints:

m == grid.length
n == grid[i].length
1 <= m, n <= 200
0 <= grid[i][j] <= 200
"""

class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        
        m = len(grid)
        n = len(grid[0])

        INF = 100005

        cache = [[None] * n for _ in range(m)]

        def dp(i: int, j: int) -> int:
            if not (0 <= i < m) or not (0 <= j < n):
                return INF
            
            if i == 0 and j == 0:
                return grid[0][0]


            if cache[i][j] is not None:
                return cache[i][j]

            cache[i][j] = grid[i][j] + min(dp(i - 1, j), dp(i, j - 1))
            return cache[i][j]

        return dp(m - 1, n - 1)
        