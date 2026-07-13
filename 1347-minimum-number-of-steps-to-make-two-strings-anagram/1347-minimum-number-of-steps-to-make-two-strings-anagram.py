class Solution:
    def minSteps(self, s: str, t: str) -> int:
        ans=0
        ds={i:0 for i in "abcdefghijklmnopqrstuvwxyz"}
        dt={i:0 for i in "abcdefghijklmnopqrstuvwxyz"}
        for i in s:
            ds[i]+=1
        for i in t:
            dt[i]+=1
        for i in ds:
            ans+=abs(ds[i]-dt[i])
        return ans//2