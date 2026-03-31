"""
# Definition for a Node.
class Node:
    def __init__(self, x: int, next: 'Node' = None, random: 'Node' = None):
        self.val = int(x)
        self.next = next
        self.random = random
"""
import collections
class Solution:
    def copyRandomList(self, head: 'Optional[Node]') -> 'Optional[Node]':
        """ mp=collections.defaultdict(Node)
        mp[None]=None
        curr = head
        while curr:
            mp[curr]=Node(curr.val)
            curr=curr.next
        curr = head
        while curr:
            mp[curr].next=mp[curr.next]
            mp[curr].random=mp[curr.random]
            curr=curr.next
        return mp[head] """

    
        if not head: return None
        
        mp = {} # 普通字典
        curr = head
        # 第一次遍历：只造节点
        while curr:
            mp[curr] = Node(curr.val)
            curr = curr.next
            
        curr = head
        # 第二次遍历：连线
        while curr:
            # 使用 .get(key, default) 安全处理 None
            mp[curr].next = mp.get(curr.next)
            mp[curr].random = mp.get(curr.random)
            curr = curr.next
            
        return mp[head]
            
        
        