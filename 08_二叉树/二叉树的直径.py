# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        #对于每个节点，计算左节点返回的树深度+右节点返回的树深度.这个不返回，存起来
        #然后计算自身的树高度返回给上层
        #要注意一下，这里正好左子节点的高度加右子节点的高度等于这个节点时的最长路径
        #lst=[]
        self.res=0
        def dfs(node):
            if not node:
                return 0
            left_height=dfs(node.left)
            right_height=dfs(node.right)
            #lst.append(left_height+right_height)
            self.res=max(self.res,left_height+right_height)
            return max(left_height,right_height)+1
        dfs(root)
        return self.res