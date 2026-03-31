# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        """ lst=[]
        def dfs(node):
            if not node:
                return
            dfs(node.left)
            lst.append(node.val)
            dfs(node.right)
        dfs(root)
        res=True
        for i in range(len(lst)-1):
            if lst[i] >= lst[i+1]:
                res= False
        return res 用lst储存中序遍历结果，判断是否是升序数组"""
        #中序遍历，对于搜索树，一定是升序的，所以只需要比较本次的值和前次的值的大小即可。
        #中序遍历，左右两步只负责遍历不执行操作，中间的赋值才是每次遍历要执行的东西
        self.prev=float('-inf')
        def check(root)->bool:
            if not root :
                return True
            if not check(root.left):
                return False
            if root.val <=self.prev:
                return False
            self.prev=root.val
            if not check(root.right):
                return False
            return True
        return check(root)
        
