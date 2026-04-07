"""
https://leetcode.com/problems/number-of-islands/description/?envType=study-plan-v2&envId=top-interview-150

200. Number of Islands

Given an m x n 2D binary grid grid which represents a map of '1's (land) and '0's (water), return the number of islands.

An island is surrounded by water and is formed by connecting adjacent lands horizontally or vertically. You may assume all four edges of the grid are all surrounded by water.

 

Example 1:

Input: grid = [
  ["1","1","1","1","0"],
  ["1","1","0","1","0"],
  ["1","1","0","0","0"],
  ["0","0","0","0","0"]
]
Output: 1
Example 2:

Input: grid = [
  ["1","1","0","0","0"],
  ["1","1","0","0","0"],
  ["0","0","1","0","0"],
  ["0","0","0","1","1"]
]
Output: 3
 

Constraints:

m == grid.length
n == grid[i].length
1 <= m, n <= 300
grid[i][j] is '0' or '1'.
"""

from collections import deque

class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        
        row_num = len(grid)
        col_num = len(grid[0])
        dr = [-1, 0, 1, 0]
        dc = [0, 1, 0, -1]
        LAND = '1'
        WATER = '0'

        visited = [[False] * col_num for _ in range(row_num)]

        def bfs(r: int, c: int) -> bool:
            if visited[r][c] or grid[r][c] == WATER:
                return False

            q = deque()
            q.append((r, c))
            visited[r][c] = True

            while q:
                i, j = q.popleft()

                for n in range(4):
                    nr = i + dr[n]
                    nc = j + dc[n]
                    if (0 <= nr < row_num) and (0 <= nc < col_num) and (not visited[nr][nc]) and (grid[nr][nc] == LAND):
                        q.append((nr, nc) )
                        visited[nr][nc] = True
            
            return True
        
        cc_num = 0
        for i in range(row_num):
            for j in range(col_num):
                cc_num += 1 if bfs(i, j) else 0
        
        return cc_num

