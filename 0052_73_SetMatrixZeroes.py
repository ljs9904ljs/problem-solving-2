"""
https://leetcode.com/problems/set-matrix-zeroes/description/?envType=study-plan-v2&envId=top-interview-150

73. Set Matrix Zeroes

Given an m x n integer matrix matrix, if an element is 0, set its entire row and column to 0's.

You must do it in place.

 

Example 1:


Input: matrix = [[1,1,1],[1,0,1],[1,1,1]]
Output: [[1,0,1],[0,0,0],[1,0,1]]
Example 2:


Input: matrix = [[0,1,2,0],[3,4,5,2],[1,3,1,5]]
Output: [[0,0,0,0],[0,4,5,0],[0,3,1,0]]
 

Constraints:

m == matrix.length
n == matrix[0].length
1 <= m, n <= 200
-231 <= matrix[i][j] <= 231 - 1
 

Follow up:

A straightforward solution using O(mn) space is probably a bad idea.
A simple improvement uses O(m + n) space, but still not the best solution.
Could you devise a constant space solution?
"""

class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        m = len(matrix)
        n = len(matrix[0])


        def find_zeroes() -> list[tuple[int, int]]:
            result = []
            for i in range(m):
                for j in range(n):
                    if matrix[i][j] == 0:
                        result.append((i, j) )
            return result

        def find_zeroes_2() -> list[tuple[int, int]]:
            pass



        def fill_cross_with_zeroes(i: int, j: int):
            # for i-th row
            for c in range(n):
                matrix[i][c] = 0

            # for j-th col
            for r in range(m):
                matrix[r][j] = 0

        
        first_zeroes = find_zeroes()
        for i, j in first_zeroes:
            fill_cross_with_zeroes(i, j)
        