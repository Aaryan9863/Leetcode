class Solution:
    def letterCasePermutation(self,s:str)->list[str]:
        res,ans,n=[],[],len(s)
        def solve(i):
            if i>=n:
                res.append("".join(ans))
                return
            if s[i].isdigit():
                ans.append(s[i])
                solve(i+1)
                ans.pop()
            else:
                ans.append(s[i].lower())
                solve(i+1)
                ans.pop()
                ans.append(s[i].upper())
                solve(i+1)
                ans.pop()
        solve(0)
        return res