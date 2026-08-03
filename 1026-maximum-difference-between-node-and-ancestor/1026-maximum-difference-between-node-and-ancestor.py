# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxAncestorDiff(self, root: Optional[TreeNode]) -> int:
        def solve(node,maxval,minval):
            if not node:
                return maxval-minval
            maxval=max(maxval,node.val)
            minval=min(minval,node.val)
            left=solve(node.left,maxval,minval)
            right=solve(node.right,maxval,minval)
            return max(left,right)
        return solve(root,root.val,root.val)