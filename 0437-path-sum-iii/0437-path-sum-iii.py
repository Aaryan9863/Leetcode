# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> int:
        ans=0
        def solve(node,val):
            nonlocal ans
            if not node:
                return 
            val+=node.val
            if val==targetSum:
                ans+=1
            solve(node.left,val)
            solve(node.right,val)
        def traverse(node):
            if not node:
                return
            solve(node,0)
            traverse(node.left)
            traverse(node.right)
        traverse(root)
        return ans