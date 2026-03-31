# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def swapPairs(self, head: Optional[ListNode]) -> Optional[ListNode]:
        node0=ListNode(-1,head)
        node1=head
        while node1 and node1.next:
            node2=node1.next
            node3=node2.next

            node0.next=node2
            node2.next=node1
            node1.next=node3


            node0=node1
            node1=node3
        
        return head.next
#node0前一组交换完的末尾指针
#node1每组的第一个指针
#node2每组的第二个指针
#node3下一组的第一个指针
            
            