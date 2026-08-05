class Solution:
    def maxPairStrength(self, nums: list[int]) -> int:
        ans=0
        size=len(nums)
        for i in range(size):
            for j in range(i,size):
                ans=max(ans,(nums[i]*nums[j])//((math.gcd(nums[i],nums[j]))**2))
        return ans