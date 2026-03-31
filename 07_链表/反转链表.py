from typing import Optional
# Definition for singly-linked list.
class ListNode:
     def __init__(self, val=0, next=None):
         self.val = val
         self.next = next
class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        if not head:
            return None
        """ addr = []
        cur = head
        while cur:
            addr.append(cur)
            cur =cur.next
            
        for i in range(len(addr)-1,0,-1):
            addr[i].next=addr[i-1]
        
        addr[0].next=None

        return addr[-1]存在list里"""
        cur = head
        pre = None
        while cur:
            next_node=cur.next
            cur.next = pre
            pre = cur
            """ if next_node ==None:
                return cur """
            cur=next_node
        return pre
#注意每次变得就是该节点的next，next变为pre，pre要更新。 
        
            
            
            
            


