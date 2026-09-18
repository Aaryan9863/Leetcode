# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minDepth(self, root: TreeNode | None) -> int:
        if not root:
            return 0 
        ans=float('inf')
        def dfs(node,size):
            nonlocal ans
            if not node.left and not node.right:
                ans=min(ans,size)
                return
            if node.left:
                dfs(node.left,size+1)
            if node.right:
                dfs(node.right,size+1)
        dfs(root,1)
        return ans