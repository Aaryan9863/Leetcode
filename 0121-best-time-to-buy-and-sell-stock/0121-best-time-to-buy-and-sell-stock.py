class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        ans=0
        mini=float("inf")
        for i in prices:
            if i<mini:
                mini=i
            elif i-mini>ans:
                ans=i-mini
        return ans