class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        n=len(nums)
        mx=max(max(nums),k)
        bits=0
        while mx>0:
            bits+=1
            mx//=2
        last_zero=[-1]*bits
        ans=0
        for i in range(n):
            x=nums[i]
            lo=-1
            hi=i
            for b in range(bits):
                mask=1<<b
                if (x&mask)==0:
                    last_zero[b]=i
                if (k&mask)!=0:
                    if last_zero[b]>lo:
                        lo=last_zero[b]
                else:
                    if last_zero[b]<hi:
                        hi=last_zero[b]
            if hi>lo:
                ans+=hi-lo
        return ans