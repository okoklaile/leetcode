# Definition for singly-linked list.
from ast import List
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        prehead=ListNode(-1)#创建了一个节点
        prev = prehead
        while list1 and list2:
            if list1.val <= list2.val:
                prev.next=list1
                list1=list1.next
            else:
                prev.next = list2
                list2=list2.next
            prev=prev.next
        #到这一步要么list1为none要么list2为none
        prev.next = list1 if list1 is not None else list2
        return prehead.next
        #不能每次两个处理，每次只在创建的新链表后接一个节点。哪个小接哪个然后把指针后移。最终会有一个的末尾节点被忽略要补上。


        


            
