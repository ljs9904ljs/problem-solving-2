"""
https://leetcode.com/problems/same-tree/description/?envType=study-plan-v2&envId=top-interview-150

100. Same Tree

Given the roots of two binary trees p and q, write a function to check if they are the same or not.

Two binary trees are considered the same if they are structurally identical, and the nodes have the same value.

 

Example 1:


Input: p = [1,2,3], q = [1,2,3]
Output: true
Example 2:


Input: p = [1,2], q = [1,null,2]
Output: false
Example 3:


Input: p = [1,2,1], q = [1,1,2]
Output: false
 

Constraints:

The number of nodes in both trees is in the range [0, 100].
-104 <= Node.val <= 104
"""

# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSameTree(self, p: Optional[TreeNode], q: Optional[TreeNode]) -> bool:
        if p is None and q is None:
            return True
        # if (p and q) is False:
        #     return False
        
        if (p is None and q is not None) or (p is not None and q is None):
            return False

        
        def serialize(node: TreeNode) -> list:

            result = []
            result.append(node)
            q = []
            q.append(node)

            while len(q) != 0:
                n = q.pop()
                result.append(n.left)
                result.append(n.right)
                if n.left:
                    q.append(n.left)
                if n.right:
                    q.append(n.right)
            
            return result
        
        def is_same_lists(l1: list, l2: list) -> bool:
            if len(l1) != len(l2):
                return False
            
            for i in range(0, len(l1)):
                if (l1[i] is None and l2[i] is not None) or (l1[i] is not None and l2[i] is None):
                    return False
                if l1[i] and l2[i] and l1[i].val != l2[i].val:
                    return False
            
            return True
        
        p_list = serialize(p)
        q_list = serialize(q)

        return is_same_lists(p_list, q_list)