# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def invertTree(self, root: Optional[TreeNode]) -> Optional[TreeNode]:
        """ #不返回东西就不需要赋值，直接递归，然后对节点操作。
        #命令某一层该做什么事
        def dfs(node):
            if not node:
                return 


            dfs(node.left)
            dfs(node.right)

            node.left,node.right=node.right,node.left
        
        
        dfs(root)
        return root """
        def dfs(node):
            if not node:
                return 
            left = dfs(node.left)
            right = dfs(node.right)
            
            node.left=right
            node.right=left
            return node
        dfs(root)
        return root
        #返回值，这里是返回完成翻转操作后的非叶子节点。