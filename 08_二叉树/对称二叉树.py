# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import copy
class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        """ tmp = copy.deepcopy(root)
        def dfs(node):
            if not node:
                return
            left=dfs(node.left)
            right=dfs(node.right)
            node.left=right
            node.right=left
            return node
        dfs(root)
        def isSameTree(p, q):
            if not p and not q: return True # 都为空，相同
            if not p or not q: return False # 一个为空一个不为，不同
            if p.val != q.val: return False # 值不同，不同
            # 递归比较左右子树
            return isSameTree(p.left, q.left) and isSameTree(p.right, q.right)
        return isSameTree(root,tmp) 
        先复制，在对其中一个翻转，然后比较两个一样吗
        比较用的是两个二叉树的递归，递归调用时输入两个二叉树的left，right即可"""
        left=root.left
        right=root.right
        def check(left,right):
            if not left and not right:
                return True
            if not left or not right:
                return False
            if left.val != right.val:
                return False
                
            isSame_left=check(left.left,right.right)
            #这个递归是，左边的一直往左，右边的一直往右
            isSame_right=check(left.right,right.left)

            return isSame_left and isSame_right
        return check(left,right)
        #对root的左右子树进行双递归
        #过程中只需比较指针上的值是否相等，其他全靠指针自己移动到对的位置
        #左边的树的left要等于右边的树的right
