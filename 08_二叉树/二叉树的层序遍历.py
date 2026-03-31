# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import collections
class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        if not root:
            return []
        lst=collections.deque()
        lst.append(root)
        res=[]
        while lst:
            n=len(lst)
            tmp=[]
            for _ in range(n):
                node = lst.popleft()
                tmp.append(node.val)
                if node.left:
                    lst.append(node.left)
                if node.right:
                    lst.append(node.right)
            res.append(tmp)
        return res
#bfs要用一个deque双向列表维护，每次循环，首先pop队首元素，这是这轮要处理的节点。然后把这个节点的左右都append到列表中。
#这道题层序遍历，还需要每层一块处理。只需对每个deque记录长度n，循环n次即可处理完这一层。