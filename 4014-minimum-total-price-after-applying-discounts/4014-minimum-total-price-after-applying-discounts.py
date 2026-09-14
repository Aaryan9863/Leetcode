class Solution:
    def minPrice(self, prices: list[int], discounts: list[int]) -> float:
        ans=0
        prices.sort(reverse=True)
        discounts.sort(reverse=True)
        psize,dsize=len(prices),len(discounts)
        p,d=0,0
        while p<psize and d<dsize:
            ans+=prices[p]*(100-discounts[d])/100
            p+=1
            d+=1
        while p<psize:
            ans+=prices[p]
            p+=1
        return ans