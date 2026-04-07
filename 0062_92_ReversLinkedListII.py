"""
https://leetcode.com/problems/reverse-linked-list-ii/description/?envType=study-plan-v2&envId=top-interview-150

92. Reverse Linked List II

Given the head of a singly linked list and two integers left and right where left <= right, reverse the nodes of the list from position left to position right, and return the reversed list.

 

Example 1:


Input: head = [1,2,3,4,5], left = 2, right = 4
Output: [1,4,3,2,5]
Example 2:

Input: head = [5], left = 1, right = 1
Output: [5]
 

Constraints:

The number of nodes in the list is n.
1 <= n <= 500
-500 <= Node.val <= 500
1 <= left <= right <= n
 

Follow up: Could you do it in one pass?
"""



# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseBetween(self, head: Optional[ListNode], left: int, right: int) -> Optional[ListNode]:
        if left == right:
            return head

        assert left < right


        # sub_head = None
        # sub_tail = None

        # idx = 1
        # cur = head
        # prev = None
        # nxt = None
        # while cur != None:
        #     if idx == left:
        #         sub_head = cur
        #     elif idx == right:
        #         sub_tail = cur
            
        #     prev = cur

        #     cur = cur.next
        #     idx += 1

        #     nxt = cur.next if cur is not None else None

        
        idx = 1
        cur = head
        values = []
        while cur != None:
            values.append(cur.val)
            cur = cur.next
        
        values = values[:left-1] + list(reversed(values[left-1:right])) + values[right+1-1:]

        hd = ListNode(val=values[0])
        cur = hd

        for v in values[1:]:
            cur.next = ListNode(val=v)
            cur = cur.next
        
        return hd
        


