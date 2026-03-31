# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        #最近公共祖先：满足这个节点x是p，q的公共祖先，并且这个x的左右节点都不是p，q的公共祖先即可
        #left或right返回的是：有p或q就返回节点，没有就不返回
        if not root:
            return None
        #退出递归：搜到尽头还是没有p，q
        if root ==p or root==q:
            return root
        #退出递归：搜到了p，q
        left=self.lowestCommonAncestor(root.left,p,q)
        right=self.lowestCommonAncestor(root.right,p,q)
        if left and right:
            return root
        if not left and not right:
            return None
        if right:
            return right
        if left:
            return left
        #如果在过程中找到了root，这个root会一直被传到顶层根节点，然后正确返回
        #如果过程中一直没找到root，而只有left或right，那么直到返回顶部，进行最后一次判定。
        #整个过程是先找到p和q然后往上面传递，直到找到祖先，这个祖先就是题目所求，然后一直返回到顶部。
        

        
