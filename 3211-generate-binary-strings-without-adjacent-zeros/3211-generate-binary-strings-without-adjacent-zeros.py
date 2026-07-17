class Solution:
    def validStrings(self, n: int) -> List[str]:
        ans=[]
        def solve(ans,n,s):
            if len(s)==n:
                ans.append(s)
                return
            solve(ans,n,s+'1')
            if len(s)==0 or s[-1]=='1':
                solve(ans,n,s+'0')
        solve(ans,n,"")
        return ans 