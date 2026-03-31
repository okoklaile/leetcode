# Definition for singly-linked list.
import collections


class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None

class Solution:
    def detectCycle(self, head: Optional[ListNode]) -> Optional[ListNode]:
        set_1=set()
        cur = head
        while cur:
            if cur in set_1:
                return cur
            set_1.add(cur)
            cur=cur.next
        return None
