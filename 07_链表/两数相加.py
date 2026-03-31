# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        """ cur1=l1
        val1=[]
        num1=0
        cur2=l2
        val2=[]
        num2=0
        while cur1:
            val1.append(cur1.val)
            cur1=cur1.next
        while cur2:
            val2.append(cur2.val)
            cur2=cur2.next
        print(val1)
        for i in range(len(val1)):
            num1=num1+(val1[i]*10**i)
        for i in range(len(val2)):
            num2=num2+(val2[i]*10**i)
        num3=num1+num2
        print(num3)
        str_num3=str(num3)
        prehead=ListNode(-1)
        pre =prehead
        for i in range(len(str_num3)-1,-1,-1):
            pre.next=ListNode(int(str_num3[i]))
            pre=pre.next
        return prehead.next 这个是暴力做法，python的数字可以无限大"""
        prehead = ListNode(-1)
        prev = prehead
        carry=0
        while l1 and l2:
            sum=l1.val+l2.val+carry#不仅有该位的两数，还有前面给出的进位carry
            val=sum%10
            carry=(sum-val)//10#要计算进位
            prev.next=ListNode(val)
            l1=l1.next
            l2=l2.next
            prev=prev.next
        if l1 is None:#短的遍历完，要遍历剩下的长的
            while l2 :
                sum=l2.val+carry
                val=sum%10
                carry=(sum-val)//10
                prev.next=ListNode(val)
                l2=l2.next
                prev=prev.next
            if carry:
                prev.next=ListNode(1)#考虑是否有进位
        else:
            while l1 :
                sum=l1.val+carry
                val=sum%10
                carry=(sum-val)//10
                prev.next=ListNode(val)
                l1=l1.next
                prev=prev.next
            if carry:
                prev.next=ListNode(1)
        return prehead.next