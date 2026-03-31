from typing import Optional
import collections

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def sortList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        """ curr=head
        vals=[]
        while curr:
            vals.append(curr.val)
            curr=curr.next
        vals.sort()
        curr=head
        i=0
        while curr:
            curr.val=vals[i]
            i+=1
            curr=curr.next
        return head 利用数组直接sort，之后直接在原链表上改值"""
        #把链表分成两半
        if not head or not head.next:
            return head
        left=head
        right = head
        while right.next and right.next.next:
            left=left.next
            right=right.next.next
        right=left.next
        left.next=None
        #记得断链
        #开始递归
        left=self.sortList(head)
        right=self.sortList(right)
        
        return self.merge(left,right)
    def merge(self, list1: Optional[ListNode],list2: Optional[ListNode]):
            #merge操作，让两个有序的链表合并成一个有序链表
            prehead=ListNode(-1)
            prev=prehead
            while list1 and list2:
                if list1.val<=list2.val:
                    prev.next=list1
                    list1=list1.next
                else:
                    prev.next=list2
                    list2=list2.next
                prev=prev.next
            prev.next=list1 if list1 is not None else list2
            return prehead.next


def create_linked_list(arr):
    if not arr: return None
    head = ListNode(arr[0])
    curr = head
    for val in arr[1:]:
        curr.next = ListNode(val)
        curr = curr.next
    return head

def print_linked_list(head):
    arr = []
    while head:
        arr.append(head.val)
        head = head.next
    print(arr)

if __name__ == '__main__':
    solution = Solution()

    # 测试用例 1
    arr1 = [4, 2, 1, 3]
    print(f"测试用例 1 - 输入: {arr1}")
    head1 = create_linked_list(arr1)
    res1 = solution.sortList(head1)
    print("输出: ", end="")
    print_linked_list(res1)

"""     # 测试用例 2
    arr2 = [-1, 5, 3, 4, 0]
    print(f"\n测试用例 2 - 输入: {arr2}")
    head2 = create_linked_list(arr2)
    res2 = solution.sortList(head2)
    print("输出: ", end="")
    print_linked_list(res2)

    # 测试用例 3: 空链表
    arr3 = []
    print(f"\n测试用例 3 - 输入: {arr3}")
    head3 = create_linked_list(arr3)
    res3 = solution.sortList(head3)
    print("输出: ", end="")
    print_linked_list(res3) """


