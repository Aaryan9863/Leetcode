class Solution:
    def minimumCost(self,nums:list[int],k:int)->int:
        Mod=10**9+7
        rem,cost,curr=k,0,0
        for x in nums:
            while rem<x:
                cnt=(x-rem+k-1)//k
                added_cost=cnt*curr + (cnt*(cnt+1))//2
                cost=(cost+added_cost)%Mod
                curr+=cnt
                rem+=cnt*k
            rem-=x
        return cost