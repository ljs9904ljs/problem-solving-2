"""
https://leetcode.com/problems/word-search/description/?envType=study-plan-v2&envId=top-interview-150

79. Word Search

Given an m x n grid of characters board and a string word, return true if word exists in the grid.

The word can be constructed from letters of sequentially adjacent cells, where adjacent cells are horizontally or vertically neighboring. The same letter cell may not be used more than once.

 

Example 1:


Input: board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "ABCCED"
Output: true
Example 2:


Input: board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "SEE"
Output: true
Example 3:


Input: board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]], word = "ABCB"
Output: false
 

Constraints:

m == board.length
n = board[i].length
1 <= m, n <= 6
1 <= word.length <= 15
board and word consists of only lowercase and uppercase English letters.
 

Follow up: Could you use search pruning to make your solution faster with a larger board?
"""

from copy import deepcopy
from collections import defaultdict


class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m = len(board)
        n = len(board[0])
        
        dr = [-1, 0, 1, 0]
        dc = [0, 1, 0, -1]

        VISITED = ""

        validate = dict()
        for i in range(m):
            for j in range(n):
                if board[i][j] not in validate:
                    validate[board[i][j]] = 1
                else:
                    validate[board[i][j]] += 1

        word_char = defaultdict(int)
        for c in word:
            word_char[c] += 1
        
        for c in word_char:
            if (c not in validate) or (validate[c] < word_char[c]):
                return False

        #### If we only use the code below, it took about 4 seconds. However, with the validation code above we can dramatically make it faster. With it, runtime took 591ms!

        def backtrack(i: int, j: int, k: int) -> bool:

            if not (0 <= i < m) or not (0 <= j < n):
                return False
            
            if board[i][j] != word[k]:  # VISITED will work here.
                return False
            
            if k == len(word) - 1:
                return True

            original_val = board[i][j]
            board[i][j] = VISITED
            for d in range(4):
                nr = i + dr[d]
                nc = j + dc[d]

                if backtrack(nr, nc, k + 1):
                    return True

            board[i][j] = original_val
            return False

        
        for i in range(m):
            for j in range(n):
                if backtrack(i, j, 0):
                    return True
        
        return False



        ######################################################
        # The solution below took about 6 seconds for runtime.

        # cache = dict()
        # validate = dict()
        # for i in range(m):
        #     for j in range(n):
        #         if board[i][j] not in validate:
        #             validate[board[i][j]] = 1
        #         else:
        #             validate[board[i][j]] += 1

        # word_char = defaultdict(int)
        # for c in word:
        #     word_char[c] += 1
        
        # for c in word_char:
        #     if (c not in validate) or (validate[c] < word_char[c]):
        #         return False


        # def dfs(visited: list[list[bool]], r: int, c: int, target_s: str) -> bool:
        #     if f"{r}_{c}_{target_s}" in cache:
        #         return cache[f"{r}_{c}_{target_s}"]
            
        #     if len(target_s) < 1:
        #         # cache[f"{r}_{c}_{target_s}"] = False
        #         return False

        #     visited[r][c] = True
        #     if board[r][c] == target_s[0]:
        #         if len(target_s) == 1:
        #             cache[f"{r}_{c}_{target_s}"] = True
        #             return True
        #         else:
        #             for i in range(4):
        #                 nr = r + dr[i]
        #                 nc = c + dc[i]
        #                 if (0 <= nr < m) and (0 <= nc < n) and (board[nr][nc] == target_s[1]) and (not visited[nr][nc]):
        #                     if dfs(deepcopy(visited), nr, nc, target_s[1:]):
        #                         cache[f"{r}_{c}_{target_s}"] = True
        #                         return True

        #     # cache[f"{r}_{c}_{target_s}"] = False
        #     return False

        # """
        # ["A","B","C","E"]
        # ["S","F","E","S"]
        # ["A","D","E","E"]

        # "ABCE FSAD EESE"


        # ["A","B","E"]
        # ["B","C","D"]
        # """
        # for i in range(m):
        #     for j in range(n):
        #         visited = [[False] * n for _ in range(m)]
        #         if dfs(visited, i, j, word):
        #             return True
        
        # return False
            