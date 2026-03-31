# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
class Solution:
    def isPalindrome(self, head: Optional[ListNode]) -> bool:
        if head.next==None:
            return True
        first_end=self.end_of_first_half(head)
        second_half=first_end.next
        second_half=self.reverse(second_half)
        first_end.next=None
        #断开链表，这样就行，前一半的末尾的next为None        
        cnr1=head
        cnr2=second_half
        res =False
        while cnr2 and cnr1.val==cnr2.val:
            cnr1=cnr1.next
            cnr2=cnr2.next
            if cnr2==None:
                res= True
        first_end.next=second_half
        return res
        """ cur = head
        vals=[]
        while cur:
            vals.append(cur.val)
            cur = cur.next
        return vals == vals[::-1] """
#暴力方法，存数组然后比较即可。注意::x指的是每x个数中取一个，默认取第一个。y::x，y指的是起始值在第y个，之后开始取值。x是负数则为倒过来取
    def reverse(self, head: Optional[ListNode]) ->Optional[ListNode]:
        cnr = head
        pre=None
        while cnr :
            next=cnr.next
            cnr.next=pre
            pre=cnr
            cnr=next
        return pre
    def end_of_first_half(self, head: Optional[ListNode])->Optional[ListNode]:
        slow = head
        fast = head
        while fast.next is not None and fast.next.next is not None:
            fast=fast.next.next
            slow=slow.next
        return slow
#找前一半的末尾，快慢指针，一个一次一步，一个一次两步。最后slow会落到链表的中间或者前一半的末尾。
#条件fast.next is not None and fast.next.next is not None:要满足fast.next.next存在就一定要有fast.next is not None。