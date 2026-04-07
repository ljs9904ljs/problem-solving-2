"""
https://leetcode.com/problems/game-of-life/description/?envType=study-plan-v2&envId=top-interview-150

289. Game of Life

According to Wikipedia's article: "The Game of Life, also known simply as Life, is a cellular automaton devised by the British mathematician John Horton Conway in 1970."

The board is made up of an m x n grid of cells, where each cell has an initial state: live (represented by a 1) or dead (represented by a 0). Each cell interacts with its eight neighbors (horizontal, vertical, diagonal) using the following four rules (taken from the above Wikipedia article):

Any live cell with fewer than two live neighbors dies as if caused by under-population.
Any live cell with two or three live neighbors lives on to the next generation.
Any live cell with more than three live neighbors dies, as if by over-population.
Any dead cell with exactly three live neighbors becomes a live cell, as if by reproduction.
The next state of the board is determined by applying the above rules simultaneously to every cell in the current state of the m x n grid board. In this process, births and deaths occur simultaneously.

Given the current state of the board, update the board to reflect its next state.

Note that you do not need to return anything.

 

Example 1:


Input: board = [[0,1,0],[0,0,1],[1,1,1],[0,0,0]]
Output: [[0,0,0],[1,0,1],[0,1,1],[0,1,0]]
Example 2:


Input: board = [[1,1],[1,0]]
Output: [[1,1],[1,1]]
 

Constraints:

m == board.length
n == board[i].length
1 <= m, n <= 25
board[i][j] is 0 or 1.
 

Follow up:

Could you solve it in-place? Remember that the board needs to be updated simultaneously: You cannot update some cells first and then use their updated values to update other cells.
In this question, we represent the board using a 2D array. In principle, the board is infinite, which would cause problems when the active area encroaches upon the border of the array (i.e., live cells reach the border). How would you address these problems?
"""


class Solution:
    def gameOfLife(self, board: List[List[int]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        
        """
        0 -> 1: 3
        0 -> 0: 4
        1 -> 1: 6
        1 -> 0: 7

        """
        m = len(board)
        n = len(board[0])
        DEAD = 0
        LIVE = 1

        D2L = 3
        D2D = 4
        L2L = 6
        L2D = 7


        def get_val(r: int, c: int) -> int:
            if not (0 <= r < m and 0 <= c < n):
                # Out of the board
                return DEAD
            
            if board[r][c] <= 1:
                return board[r][c]
            elif board[r][c] < 5:
                return DEAD
            else:
                return LIVE
        

        def count_live_neighbors(r: int, c: int) -> int:
            dr = [-1, -1, -1, 0, 0, 1, 1, 1]
            dc = [-1, 0, 1, -1, 1, -1, 0, 1]
            cnt = 0

            # Exclude (r, c)
            for d in range(8): 
                nr = r + dr[d]
                nc = c + dc[d]
                cnt += get_val(nr, nc)
            
            return cnt

        
        def apply_at_once():
            for i in range(m):
                for j in range(n):
                    if board[i][j] == L2L:
                        board[i][j] = LIVE
                    elif board[i][j] == L2D:
                        board[i][j] = DEAD
                    elif board[i][j] == D2L:
                        board[i][j] = LIVE
                    else:
                        board[i][j] = DEAD


        for i in range(m):
            for j in range(n):
                if get_val(i, j) == LIVE:
                    if 2 <= count_live_neighbors(i, j) <= 3:
                        board[i][j] = L2L
                    else:
                        board[i][j] = L2D
                else:
                    if count_live_neighbors(i, j) == 3:
                        board[i][j] = D2L
                    else:
                        board[i][j] = D2D

        apply_at_once()