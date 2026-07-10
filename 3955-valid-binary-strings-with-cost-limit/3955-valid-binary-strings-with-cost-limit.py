class Solution:
    def generateValidStrings(self, n: int, k: int) -> list[str]:
        ans = []
        s = []
        def solve(i,k):
            if k<0:
                return
            if i==n:
                ans.append(''.join(s))
                return
            s.append('0')
            solve(i+1,k)
            s.pop()
            if not s or s[-1] == '0':
                s.append('1')
                solve(i+1,k-i) 
                s.pop()
        solve(0,k)
        return ans