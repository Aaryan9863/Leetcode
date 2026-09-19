# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def maxLevelSum(self, root: TreeNode | None) -> int:
        queue=[root]
        level=1
        ans=float('-inf')
        idx=0
        while queue:
            size=len(queue)
            cursum=0
            for i in range(size):
                Node=queue.pop(0)
                cursum+=Node.val
                if Node.right:
                    queue.append(Node.right)
                if Node.left:
                    queue.append(Node.left)
            if cursum>ans:
                idx,ans=level,cursum
            level+=1
        return idx