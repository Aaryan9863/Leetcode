class Solution:
    def concatenatedBinary(self, n: int) -> int:
        ans=0
        length=0
        for i in range(1,n+1):
            if (i&(i-1))==0: #NOTE:-Because at a power of two the number of digits in its representaion increases by one
                length+=1
            ans=((ans<<length)%(10**9+7) + i)%(10**9+7)
        return ans%(10**9+7)