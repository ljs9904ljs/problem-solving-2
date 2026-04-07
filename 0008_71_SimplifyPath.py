"""
https://leetcode.com/problems/simplify-path/description/?envType=study-plan-v2&envId=top-interview-150

71. Simplify Path

You are given an absolute path for a Unix-style file system, which always begins with a slash '/'. Your task is to transform this absolute path into its simplified canonical path.

The rules of a Unix-style file system are as follows:

A single period '.' represents the current directory.
A double period '..' represents the previous/parent directory.
Multiple consecutive slashes such as '//' and '///' are treated as a single slash '/'.
Any sequence of periods that does not match the rules above should be treated as a valid directory or file name. For example, '...' and '....' are valid directory or file names.
The simplified canonical path should follow these rules:

The path must start with a single slash '/'.
Directories within the path must be separated by exactly one slash '/'.
The path must not end with a slash '/', unless it is the root directory.
The path must not have any single or double periods ('.' and '..') used to denote current or parent directories.
Return the simplified canonical path.

Example 1:

Input: path = "/home/"

Output: "/home"

Explanation:

The trailing slash should be removed.

Example 2:

Input: path = "/home//foo/"

Output: "/home/foo"

Explanation:

Multiple consecutive slashes are replaced by a single one.

Example 3:

Input: path = "/home/user/Documents/../Pictures"

Output: "/home/user/Pictures"

Explanation:

A double period ".." refers to the directory up a level (the parent directory).

Example 4:

Input: path = "/../"

Output: "/"

Explanation:

Going one level up from the root directory is not possible.

Example 5:

Input: path = "/.../a/../b/c/../d/./"

Output: "/.../b/d"

Explanation:

"..." is a valid name for a directory in this problem.

 

Constraints:

1 <= path.length <= 3000
path consists of English letters, digits, period '.', slash '/' or '_'.
path is a valid absolute Unix path.
"""

class Solution:
    def simplifyPath(self, path: str) -> str:
        
        # clean '.'
        # path = path.replace('/./', '')
        # path = "/" + path # if duplicated '/' appears in the front side, I will be removed when duplication clean up stage.

        # compress multiple '/'
        # checker = []
        # p = ""
        # i = 0
        # while i < len(path):
        #     if i == '/':
        #         j = i
        #         while j < len(path) and path[j] == '/':
        #             j += 1
        #         checker.append((i, j) )
        #         i = j + 1
        #     else:
        #         i += 1
        
        
        # for i in range(len(checker) - 1):
        #     from1, to1 = checker[i]
        #     from2, to2 = checker[i + 1]

        #     p += "/" + path[to1 + 1: from2]

        #     if (i == len(checker) - 2) and (to2 + 1) <= len(path) - 1:
        #         p += path[to2 + 1:]

        # handle '..'
        # '/..' -> '/'
        # '/veronika/..' -> '/'
        # '/abc/you/..' -> '/abc'
        # '/../../' -> '/'

        chunks = path.split('/')
        chunks = [chunk for chunk in chunks if chunk != '']
        s = []
        for chunk in chunks:
            if len(s) == 0:
                if chunk == '.' or chunk == '..':
                    continue
                else:
                    s.append(chunk)
            else:
                if chunk == '.':
                    continue
                elif chunk == '..':
                    s.pop()
                else:
                    s.append(chunk)
        
        path = "/" + "/".join(s)

        # clean trailing '/'
        # if path[-1] == '/':
        #     path = path[:len(path) - 2]

        return path