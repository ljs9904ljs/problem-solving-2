"""
https://leetcode.com/problems/binary-tree-right-side-view/description/?envType=study-plan-v2&envId=top-interview-150

199. Binary Tree Right Side View

Given the root of a binary tree, imagine yourself standing on the right side of it, return the values of the nodes you can see ordered from top to bottom.

 

Example 1:

Input: root = [1,2,3,null,5,null,4]

Output: [1,3,4]

Explanation:



Example 2:

Input: root = [1,2,3,4,null,null,null,5]

Output: [1,3,4,5]

Explanation:



Example 3:

Input: root = [1,null,3]

Output: [1,3]

Example 4:

Input: root = []

Output: []

 

Constraints:

The number of nodes in the tree is in the range [0, 100].
-100 <= Node.val <= 100
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right


class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if root is None:
            return []
        
        def bfs(node: TreeNode) -> list[int]:
            q = []
            d = dict()

            q.append((node, 0))
            if 0 not in d:
                d[0] = []
            d[0].append(node)

            while len(q) != 0:
                n, level = q.pop(0)

                if n.left is not None:
                    q.append((n.left, level + 1))
                    if level + 1 not in d:
                        d[level + 1] = []
                    d[level + 1].append(n.left)
                if n.right is not None:
                    q.append((n.right, level + 1))
                    if level + 1 not in d:
                        d[level + 1] = []
                    d[level + 1].append(n.right)
            
            result = []
            for level in d:
                result.append(d[level][-1].val)
            
            return result
        
        return bfs(root)