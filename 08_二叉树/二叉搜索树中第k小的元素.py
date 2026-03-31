# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        self.cnt=0
        self.res=None
        def dfs(node,k):
            if not node:
                return 
            dfs(node.left,k)
            self.cnt+=1
            if self.cnt==k:
                self.res=node.val
            dfs(node.right,k)
        dfs(root,k)
        return self.res
        #二叉搜索树，中序遍历一定是升序的，所以遍历时记个数，到了第k个就是第k大的数。