"""
https://leetcode.com/problems/copy-list-with-random-pointer/?envType=study-plan-v2&envId=top-interview-150

138. Copy List with Random Pointer

A linked list of length n is given such that each node contains an additional random pointer, which could point to any node in the list, or null.

Construct a deep copy of the list. The deep copy should consist of exactly n brand new nodes, where each new node has its value set to the value of its corresponding original node. Both the next and random pointer of the new nodes should point to new nodes in the copied list such that the pointers in the original list and copied list represent the same list state. None of the pointers in the new list should point to nodes in the original list.

For example, if there are two nodes X and Y in the original list, where X.random --> Y, then for the corresponding two nodes x and y in the copied list, x.random --> y.

Return the head of the copied linked list.

The linked list is represented in the input/output as a list of n nodes. Each node is represented as a pair of [val, random_index] where:

val: an integer representing Node.val
random_index: the index of the node (range from 0 to n-1) that the random pointer points to, or null if it does not point to any node.
Your code will only be given the head of the original linked list.

 

Example 1:


Input: head = [[7,null],[13,0],[11,4],[10,2],[1,0]]
Output: [[7,null],[13,0],[11,4],[10,2],[1,0]]
Example 2:


Input: head = [[1,1],[2,1]]
Output: [[1,1],[2,1]]
Example 3:



Input: head = [[3,null],[3,0],[3,null]]
Output: [[3,null],[3,0],[3,null]]
 

Constraints:

0 <= n <= 1000
-104 <= Node.val <= 104
Node.random is null or is pointing to some node in the linked list.
"""





"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""

class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        
        def find_node(hd: Node, order: int) -> Node:
            """
                In the linked list started with 'hd',
                Find a node that its order is 'order'.
            """
            assert hd is not None
            assert order is not None and 0 <= order

            cur = hd
            cnt = 0
            while cnt < order:
                cur = cur.next
                cnt += 1
            return cur
        

        def find_order(hd: Node, target: Node) -> int:
            """
                In the linked list started with 'hd',
                Find an order of the node 'target'.
                The order is equal to or greater than 0. (order >= 0) 

                returns order or returns -1 if 'target' doesn't exist.
            """
            assert hd is not None
            assert target is not None

            cur = hd
            order = 0
            while cur != None:
                if cur == target:
                    return order
                cur = cur.next
                order += 1

            return -1
                

        if head is None:
            return None
        

        cur = head
        new_head = None
        new_cur = None
        while cur != None:
            if new_head is None:
                new_head = Node(cur.val)
                new_cur = new_head
            else:
                new_cur.next = Node(cur.val)
                new_cur = new_cur.next
            cur = cur.next
        
        # Now, we have to set Node.random pointers for each node in 'new_head'.

        cur = head
        new_cur = new_head
        while cur != None:
            if cur.random is None:
                new_cur.random = None
            else:
                target_order = find_order(head, cur.random)
                new_cur.random = find_node(new_head, target_order)

            cur = cur.next
            new_cur = new_cur.next

        return new_head

