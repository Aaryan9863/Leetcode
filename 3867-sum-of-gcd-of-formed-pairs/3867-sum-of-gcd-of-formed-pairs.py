class Solution:
    def gcdSum(self, nums: list[int]) -> int:
        prefix=[]
        mx=nums[0]
        ans=0
        for i in nums:
            mx=max(mx,i)
            prefix.append(math.gcd(mx,i))
        prefix.sort()
        l,r=0,len(nums)-1
        while l<r:
            ans+=math.gcd(prefix[l],prefix[r])
            l+=1
            r-=1
        return ans