class Solution:
    def minLights(self, lights: list[int]) -> int:
        n=len(lights)
        diff=[0]*(n+1)
        for i in range(n):
            if lights[i]>0:
                l=max(0,i-lights[i])
                r=min(n-1,i+lights[i])
                diff[l]+=1
                diff[r+1]-=1
        ans=0
        cur=0
        gap=0
        for i in range(n):
            cur+=diff[i]
            if cur==0:
                gap+=1
            else:
                if gap>0:
                    ans+=(gap+2)//3
                    gap=0
        if gap>0:
            ans+=(gap+2)//3
        return ans