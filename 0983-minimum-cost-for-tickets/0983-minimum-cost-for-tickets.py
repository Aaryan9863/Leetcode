class Solution:
    def mincostTickets(self, days: List[int], costs: List[int]) -> int:
        size=len(days)
        dp=[-1]*size
        def solve(i,size):
            if i>=size:
                return 0
            if dp[i]!=-1:
                return dp[i]
            else:
                oneday=costs[0]+solve(i+1,size)
                j=i
                maxday=days[i]+7
                while j<size and days[j]<maxday:
                    j+=1
                oneweek=costs[1]+solve(j,size)
                j=i
                maxday=days[i]+30
                while j<size and days[j]<maxday:
                    j+=1
                onemonth=costs[2]+solve(j,size)
            dp[i]=min(oneday,onemonth,oneweek)
            return dp[i]
        return solve(0,size)
