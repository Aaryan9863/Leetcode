import math
class Solution:
    def minOperations(self, nums: List[int]) -> int:
        count1=0
        steps=10**6 +1
        size=len(nums)
        for i in nums:
            if i==1:
                count1+=1
        if count1>0:
            return size-count1
        for i in range(size):
            gcd=nums[i]
            for j in range(i,size):
                gcd=math.gcd(gcd,nums[j])
                if gcd==1:
                    steps=min(steps,j-i)
        if steps==10**6 +1:
            return -1
        return steps + size -1
        