"""
https://leetcode.com/problems/valid-sudoku/?envType=study-plan-v2&envId=top-interview-150

36. Valid Sudoku

Determine if a 9 x 9 Sudoku board is valid. Only the filled cells need to be validated according to the following rules:

Each row must contain the digits 1-9 without repetition.
Each column must contain the digits 1-9 without repetition.
Each of the nine 3 x 3 sub-boxes of the grid must contain the digits 1-9 without repetition.
Note:

A Sudoku board (partially filled) could be valid but is not necessarily solvable.
Only the filled cells need to be validated according to the mentioned rules.
 

Example 1:


Input: board = 
[["5","3",".",".","7",".",".",".","."]
,["6",".",".","1","9","5",".",".","."]
,[".","9","8",".",".",".",".","6","."]
,["8",".",".",".","6",".",".",".","3"]
,["4",".",".","8",".","3",".",".","1"]
,["7",".",".",".","2",".",".",".","6"]
,[".","6",".",".",".",".","2","8","."]
,[".",".",".","4","1","9",".",".","5"]
,[".",".",".",".","8",".",".","7","9"]]
Output: true
Example 2:

Input: board = 
[["8","3",".",".","7",".",".",".","."]
,["6",".",".","1","9","5",".",".","."]
,[".","9","8",".",".",".",".","6","."]
,["8",".",".",".","6",".",".",".","3"]
,["4",".",".","8",".","3",".",".","1"]
,["7",".",".",".","2",".",".",".","6"]
,[".","6",".",".",".",".","2","8","."]
,[".",".",".","4","1","9",".",".","5"]
,[".",".",".",".","8",".",".","7","9"]]
Output: false
Explanation: Same as Example 1, except with the 5 in the top left corner being modified to 8. Since there are two 8's in the top left 3x3 sub-box, it is invalid.
 

Constraints:

board.length == 9
board[i].length == 9
board[i][j] is a digit 1-9 or '.'.
"""

class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:

        NULL = -10000
        row_len = len(board)
        col_len = len(board[0])

        my_board = [[0] * col_len for _ in range(row_len)]

        for i in range(row_len):
            for j in range(col_len):
                my_board[i][j] = NULL if board[i][j] == "." else int(board[i][j])


        def clear_list(l: list[int]) -> list[int]:
            return [e for e in l if e != NULL]


        def validate_unique(l: list[int]) -> bool:
            sub = clear_list(l)
            return len(sub) == 0 or len(sub) == len(list(set(sub)))


        def validate_min_max(l: list[int]) -> bool:
            sub = clear_list(l)
            return len(sub) == 0 or (min(sub) >= 1 and max(sub) <= 9)


        def validate_row(idx: int) -> bool:
            return validate_unique(my_board[idx]) and validate_min_max(my_board[idx])


        def validate_col(idx: int) -> bool:
            col = [row[idx] for row in my_board]
            return validate_unique(col) and validate_min_max(col)


        def validate_grid3x3(idx: int) -> bool:
            r = idx // 3
            c = idx % 3

            sub = []
            for i in range(r * 3, r * 3 + 3):
                for j in range(c * 3, c * 3 + 3):
                    sub.append(my_board[i][j])
            
            return validate_unique(sub) and validate_min_max(sub)


        def validate() -> bool:
            for i in range(0, 9):
                if not validate_row(i) or not validate_col(i) or not validate_grid3x3(i):
                    return False
            return True

        
        return validate()