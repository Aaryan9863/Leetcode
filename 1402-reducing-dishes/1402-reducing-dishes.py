class Solution:
    def maxSatisfaction(self, satisfaction: List[int]) -> int:
        #Using DP
        """
        satisfaction.sort()
        size=len(satisfaction)
        dp={}
        def solve(i,n):
            if i>=size:
                return 0
            if (i,n) in dp:
                return dp[(i,n)]
            else:
                take=(n*satisfaction[i]) + solve(i+1,n+1)
                not_take= solve(i+1,n)
            dp[(i,n)]=max(take,not_take)
            return dp[(i,n)]
        return solve(0,1)
        """
        #Optimized
        res=0
        total=0
        satisfaction.sort()
        while satisfaction and satisfaction[-1] + total > 0:
            total += satisfaction.pop()
            res += total
        return res