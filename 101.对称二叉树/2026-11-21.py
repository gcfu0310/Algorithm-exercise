# Definition for a binary tree node.
from typing import Optional
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def isSymmetric(self, root: Optional[TreeNode]) -> bool:
        def ismirror(left:Optional[TreeNode],right:Optional[TreeNode]) -> bool:
            if left is None and right is None:
                return True
            if left is None or right is None or left.val!=right.val:
                return False
            return ismirror(left.left,right.right) and ismirror(left.right,right.left)
        return root is None or ismirror(root.left,root.right)