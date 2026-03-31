# Definition for singly-linked list.
from calendar import c


class ListNode:
     def __init__(self, x):
         self.val = x
         self.next = None

class Solution:
    def getIntersectionNode(self, headA: ListNode, headB: ListNode) -> Optional[ListNode]:
        """ addr_A = [headA]
        addr_B = [headB]
        res = None
        curA = headA
        curB = headB
        while curA :
            curA = curA.next
            addr_A.append(curA)
        while curB :
            curB = curB.next
            addr_B.append(curB)
        for i in range(len(addr_A)):
            if addr_A[i] in addr_B:
                res = addr_A[i]
                return res 用两个list存太费时了，也费空间"""
        """ addr_A=set()
        addr_A.add(headA)
        res = None
        curA = headA
        curB = headB
        while curA :
            curA = curA.next
            addr_A.add(curA)
        while curB:
            if curB in addr_A:
                res = curB
                return res
            curB=curB.next """
        #用set存其中一个，再直接到另一个链表遍历即可
        pa=headA
        pb=headB
        while pa != pb:
            if pa:
                pa=pa.next
            else:
                pa=headB
            if pb:
                pb=pb.next
            else:
                pb=headA

        return pa


