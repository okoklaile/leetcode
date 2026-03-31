# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import collections


class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        """ mp=collections.defaultdict(int)
        def dfs(node,depth):
            if not node:
                return
            if depth not in mp:
                mp[depth]=node.val
            depth+=1
            dfs(node.right,depth)
            dfs(node.left,depth)
            
        dfs(root,0)
        print(mp)
        res=[0]*len(mp)
        for i in mp:
            res[i]=mp[i]
        return res 
        dfs做法，层数作为参数递给下一层"""
        if not root:
            return []
        lst = collections.deque()
        lst.append(root)
        res=[]
        while lst:
            if not lst:
                return
            n = len(lst)
            tmp=[]
            for _ in range(n):
                node = lst.popleft()
                tmp.append(node.val)
                if node.left:
                    lst.append(node.left)
                if node.right:
                    lst.append(node.right)
            res.append(tmp[-1])
        return res
        #层序遍历，注意判断if node.right:if node.left:边界条件。
        #取每一层的最后一个即可

