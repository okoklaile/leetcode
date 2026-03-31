# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import collections


class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> int:
        mp=collections.defaultdict(int)
        mp[0]=1
        self.res=0
        self.presum = 0
        def dfs(node,targetSum):
            if not node:
                return
            self.presum=self.presum+node.val
            if self.presum-targetSum in mp:
                self.res += mp[self.presum-targetSum]
                #这里是+=，并且要放到mp[self.presum]+=1前面
            mp[self.presum]+=1
            dfs(node.left,targetSum)
            dfs(node.right,targetSum)
            mp[self.presum] -= 1
            self.presum -= node.val
            #判断完删掉，否则会影响右节点
        dfs(root,targetSum)
        return self.res