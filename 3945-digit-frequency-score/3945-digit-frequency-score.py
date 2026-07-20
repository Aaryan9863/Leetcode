class Solution:
    def digitFrequencyScore(self, n: int) -> int:
        d={}
        ans=0
        while n!=0:
            if n%10 not in d:
                d[n%10]=1
            else:
                d[n%10]+=1
            n=n//10
        for i in d:
            ans+=i*d[i]
        return ans