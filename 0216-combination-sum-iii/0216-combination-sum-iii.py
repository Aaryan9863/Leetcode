class Solution:
    def combinationSum3(self, k: int, n: int) -> List[List[int]]:
        ans=[]
        res=[]
        def solve(start,n):
            if n==0 and len(res)==k:
                ans.append(res.copy())
                return
            if n<0 or len(res)>=k:
                return
            for i in range(start,10):
                res.append(i)
                solve(i+1,n-i)
                res.pop()
        solve(1,n)
        return ans