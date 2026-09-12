class Solution:
    def isHappy(self, n: int) -> bool:
        if n==1:
            return True
        s=set()
        def solve(n):
            res=0
            s.add(n)
            while n:
                res+=(n%10)**2
                n//=10
            if res in s:
                return False
            elif res<=1:
                return True
            else:
                s.add(res)
                return solve(res)
        return solve(n)