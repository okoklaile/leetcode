# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        #递归优先考虑终止条件，以及终止时向上返回什么。此外只需要考虑左右返回上来的东西在本层怎么处理，然后在返回上去。
        def dfs(node):
            if not node:
                return 0
            
            left_height=dfs(node.left)

            right_height=dfs(node.right)

            return max(left_height,right_height)+1
        
        return dfs(root)


        