# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def pathSum(self, root: Optional[TreeNode], targetSum: int) -> List[List[int]]:
        ans = []
        path = []
        def solve(node, target):
            if not node:
                return
            path.append(node.val)
            if not node.left and not node.right and target == node.val:
                ans.append(list(path))
            else:
                solve(node.left,target-node.val)
                solve(node.right,target-node.val)
            path.pop()
        solve(root,targetSum)
        return ans