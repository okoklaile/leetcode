# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxPathSum(self, root: Optional[TreeNode]) -> int:
        self.max=float('-inf')
        def dfs(node)->int:
            if not node:
                return 0
            left_gain=max(dfs(node.left),0)
            right_gain=max(dfs(node.right),0)
            self.max=max(self.max,left_gain+right_gain+node.val)
            
            return node.val+max(left_gain,right_gain)
        dfs(root)
        return self.max
    #此题和求直径一样的思想，每层给上层返回的是最大贡献，自己计算的是自己这一层的路径和。
    #所以返回的是node.val+max(left_gain,right_gain)节点值加上较大的贡献（不能两个贡献都加，那就不符合路径和的定义了）
    #计算的是left_gain+right_gain+node.val，就是本层的路径和。