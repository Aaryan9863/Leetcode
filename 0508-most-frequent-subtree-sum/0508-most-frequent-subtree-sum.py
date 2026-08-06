class Solution:
    def findFrequentTreeSum(self, root: Optional[TreeNode]) -> List[int]:
        hm={}
        ans=0
        res=[]
        def solve(node):
            nonlocal ans
            if not node:
                return 0
            val=node.val+solve(node.left)+solve(node.right)
            if val not in hm:
                hm[val]=1
            else:
                hm[val]+=1
            ans=max(ans,hm[val])
            return val
        solve(root)
        for i in hm:
            if hm[i]==ans:
                res.append(i)
        return res