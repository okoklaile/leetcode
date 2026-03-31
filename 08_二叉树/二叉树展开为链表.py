# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def flatten(self, root: Optional[TreeNode]) -> None:
        """
        Do not return anything, modify root in-place instead.
        """
        """ lst= []
        def dfs(node):
            if not node:
                return 
            lst.append(node)
            dfs(node.left)
            dfs(node.right)
        dfs(root)
        for i in range(1,len(lst)):
            root.right=lst[i]
            root.left=None
            root=root.right """
#节点按照前序遍历存在数组里
#要注意连成链表时要把左节点赋值为None，右节点赋值为lst中的正确节点。
        


        