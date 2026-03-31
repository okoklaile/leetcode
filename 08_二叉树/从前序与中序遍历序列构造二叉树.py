# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: List[int], inorder: List[int]) -> Optional[TreeNode]:
        if not preorder:
            return
        root=TreeNode(preorder[0])
        mid = inorder.index(preorder[0])
        root.left=self.buildTree(preorder[1:mid+1],inorder[:mid])
        root.right=self.buildTree(preorder[mid+1:],inorder[mid+1:])

        return root
#mid是inorder中根节点的index，也是此节点的左子树的总节点数
#对于left的递归，在前序list中首先把队首的根节点去掉，然后把所有左节点囊括进来
#结果就是preorder[1:mid+1],inorder[:mid]
#两个列表都把根节点排除了，因为创建过了