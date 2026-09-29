class Solution:
    def maxEqualAdjacentPairs(self, nums: list[int]) -> int:
        size=len(nums)
        mx=0
        same=0
        d={}
        for i in range(size-1):
            if nums[i]==nums[i+1]:
                same+=1
                continue
            pair=(min(nums[i],nums[i+1]),max(nums[i],nums[i+1]))
            if pair not in d:
                d[pair]=1
            else:
                d[pair]+=1
            if d[pair]>mx:
                tup=pair
                mx=d[pair]
        return mx+same