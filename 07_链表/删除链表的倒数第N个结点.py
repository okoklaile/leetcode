# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def removeNthFromEnd(self, head: Optional[ListNode], n: int) -> Optional[ListNode]:
        dummy = ListNode(-1,head)
        left = dummy
        right = dummy
        for x in range(n):
            right=right.next
        while right:
            if right.next is None:
                break
            left=left.next
            right=right.next
        left.next=right
        return dummy.next
#找右节点直接执行n次循环即可
#记得不是直接把待删除节点左侧的next指向右节点，那样会跳过很多，题目要求是剔除那一个结点。
        

            