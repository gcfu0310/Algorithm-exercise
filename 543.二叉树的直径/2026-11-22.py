class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
from typing import Optional
class Solution:
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        D=0
        def helper(root:Optional)->int:# 计算的是以root为根节点的二叉树深度
            nonlocal D
            if root is None:
                return 0
            left=helper(root.left)
            right=helper(root.right)
            D=max(D,left+right)# 计算直径相当于计算以每个节点为根，左右子树深度之和的最大值
            return max(left,right)+1
        helper(root)
        return D