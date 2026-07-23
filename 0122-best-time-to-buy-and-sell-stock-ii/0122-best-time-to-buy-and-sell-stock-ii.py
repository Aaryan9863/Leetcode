class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        size = len(prices)
        dp = [[-1] * 2 for i in range(size)]
        def solve(i, BuyorSell):
            if i>=size:
                return 0
            state=int(BuyorSell)
            if dp[i][state]!=-1:
                return dp[i][state]
            buy,sell,do_nothing=0,0,0
            if BuyorSell==False:
                buy=solve(i+1,True)-prices[i]
            if BuyorSell==True:
                sell=solve(i+1,False)+prices[i]
            do_nothing=solve(i+1,BuyorSell)
            dp[i][state]=max(buy,sell,do_nothing)
            return dp[i][state]
        return solve(0, False)