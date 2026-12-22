# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
class Solution:
    def maxPathSum(self, root: TreeNode | None) -> int:
        maxSum=float("-inf")
        def helper(root:TreeNode|None):
            nonlocal maxSum
            if root is None:
                return 0
            left_gain=max(helper(root.left),0)
            right_gain=max(helper(root.right),0)
            curr_sum=left_gain+right_gain+root.val
            maxSum=max(maxSum,curr_sum)
            return root.val+max(left_gain,right_gain)
        helper(root)
        return maxSum