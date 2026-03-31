# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def sortedArrayToBST(self, nums: List[int]) -> Optional[TreeNode]:
        #平衡二叉搜索树，平衡指的是左右高度差不超过1，搜索树指的是left<root<right
        if not nums:
            return None
        n=len(nums)
        mid=n//2
        root = TreeNode(nums[mid])
        root.left=self.sortedArrayToBST(nums[:mid])
        root.right=self.sortedArrayToBST(nums[mid+1:])
        return root
        #每个节点只需考虑，把列表中点当值，把left和right设置为底下返回的节点即可。