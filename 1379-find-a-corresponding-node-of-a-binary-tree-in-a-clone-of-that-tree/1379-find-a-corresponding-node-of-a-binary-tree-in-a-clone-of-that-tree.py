# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None

class Solution:
    def getTargetCopy(self, original: TreeNode, cloned: TreeNode, target: TreeNode) -> TreeNode:
        #Method 1
        """
        ans=0
        def solve(node):
            nonlocal ans
            if not node:
                return
            if node.val==target.val:
                ans=node
                return 
            solve(node.left)
            solve(node.right)
        solve(cloned)
        return ans
        """
        #Method 2
        if not original:
            return None
        if original is target:
            return cloned
        return self.getTargetCopy(original.left,cloned.left,target) or self.getTargetCopy(original.right,cloned.right,target)