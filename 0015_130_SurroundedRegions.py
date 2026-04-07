"""
https://leetcode.com/problems/surrounded-regions/description/?envType=study-plan-v2&envId=top-interview-150

130. Surrounded Regions

You are given an m x n matrix board containing letters 'X' and 'O', capture regions that are surrounded:

Connect: A cell is connected to adjacent cells horizontally or vertically.
Region: To form a region connect every 'O' cell.
Surround: A region is surrounded if none of the 'O' cells in that region are on the edge of the board. Such regions are completely enclosed by 'X' cells.
To capture a surrounded region, replace all 'O's with 'X's in-place within the original board. You do not need to return anything.

 

Example 1:

Input: board = [["X","X","X","X"],["X","O","O","X"],["X","X","O","X"],["X","O","X","X"]]

Output: [["X","X","X","X"],["X","X","X","X"],["X","X","X","X"],["X","O","X","X"]]

Explanation:


In the above diagram, the bottom region is not captured because it is on the edge of the board and cannot be surrounded.

Example 2:

Input: board = [["X"]]

Output: [["X"]]

 

Constraints:

m == board.length
n == board[i].length
1 <= m, n <= 200
board[i][j] is 'X' or 'O'.
"""


from collections import deque

class Solution:
    def solve(self, board: List[List[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """

        O = "O"
        X = "X"

        m = len(board)
        n = len(board[0])

        cc_list = []

        visited = [[False] * n for _ in range(m)]
        dr = [-1, 0, 1, 0]
        dc = [0, 1, 0, -1]

        def get_cc_from(i: int, j: int) -> list[tuple]:
            if visited[i][j]:
                return []

            if board[i][j] == X:
                visited[i][j] = True
                return []

            q = deque()
            q.append((i, j))
            visited[i][j] = True
            cc = []
            cc.append((i, j))

            while q:
                r, c = q.popleft()

                for d in range(4):
                    nr = r + dr[d]
                    nc = c + dc[d]

                    if (0 <= nr < m) and (0 <= nc < n) and (not visited[nr][nc]) and (board[nr][nc] == O):
                        q.append((nr, nc))
                        visited[nr][nc] = True
                        cc.append((nr, nc))
            
            return cc


        def is_surrounded(cc: list[tuple]) -> bool:
            for r, c in cc:
                for d in range(4):
                    nr = r + dr[d]
                    nc = c + dc[d]

                    if (0 <= nr < m) and (0 <= nc < n) and (board[nr][nc] == O or board[nr][nc] == X):
                        pass
                    else:
                        return False

            return True

        
        for i in range(m):
            for j in range(n):
                if not visited[i][j]:
                    cc = get_cc_from(i, j)

                    if len(cc) > 0:
                        cc_list.append(cc)
        
        for cc in cc_list:
            if is_surrounded(cc):
                for cc_r, cc_c in cc:
                    board[cc_r][cc_c] = X
                    
                


        