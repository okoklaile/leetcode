# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        #基本思路和两两交换一致
        prehead = ListNode(-1,head)
        prev = prehead
        while head :
            left=head
            #这里要找right节点，如果能走完k-1那就能找到，走不完那就是整个链表的结尾部分了。
            for _ in range(k-1):
                head=head.next
                if head is None:
                    prev.next=left
                    return prehead.next
            right = head
            next = right.next
            prev.next = self.reverse(left,right)

            prev=left
            head=next

            
        return prehead.next

    def reverse(self,head: Optional[ListNode],end: Optional[ListNode])-> Optional[ListNode]:
        #先把末尾的断了，这时就是翻转链表了。注意pre设置成None，毕竟翻转完最后要连的是none
        pre=None
        end.next=None
        while head :
            next=head.next
            head.next=pre
            pre = head
            head=next
        return pre
