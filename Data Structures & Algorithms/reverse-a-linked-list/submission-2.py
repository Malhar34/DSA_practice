# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        prev = None
        cur = head
        while(cur):
            saved = cur.next
            cur.next = prev # this points it backwards
            prev = cur
            cur = saved # this points cur to saved, cur only has a next and val pointer
        return prev